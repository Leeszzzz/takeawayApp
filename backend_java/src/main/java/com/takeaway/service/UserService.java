package com.takeaway.service;

import com.takeaway.config.WebConfig;
import com.takeaway.dto.user.*;
import com.takeaway.entity.User;
import com.takeaway.exception.BusinessException;
import com.takeaway.mapper.UserMapper;
import java.io.IOException;
import java.nio.file.Files;
import java.util.*;
import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

@Service
@RequiredArgsConstructor
public class UserService {
    private final UserMapper users;
    private final PasswordEncoder encoder;
    private final WebConfig web;

    public List<User> all() {
        return users.selectList(null);
    }

    public User get(long id) {
        User user = users.selectById(id);
        if (user == null) throw new BusinessException(404, "用户不存在");
        return user;
    }

    public User register(RegisterRequest req) {
        checkPhone(req.phone(), null);
        User user = new User();
        user.setPhone(req.phone());
        user.setCode(req.phone().substring(6));
        user.setName(req.name() == null ? "用户" : req.name());
        user.setAddress(req.address());
        user.setPasswordHash(encoder.encode(req.password()));
        users.insert(user);
        return user;
    }

    private void checkPhone(String phone, Long id) {
        User existing = users.findByPhone(phone);
        if (existing != null && !existing.getId().equals(id)) {
            throw new BusinessException(400, "该手机号已注册");
        }
    }

    @Transactional
    public User update(long id, UpdateUserRequest info) {
        checkPhone(info.phone(), id);
        users.updateProfile(id, info.name(), info.phone(), info.address());
        return get(id);
    }

    public User uploadAvatar(long id, MultipartFile file) throws IOException {
        get(id);
        String mime = String.valueOf(file.getContentType()).toLowerCase(Locale.ROOT);
        if (!mime.matches("image/(png|jpe?g|webp)")) throw new BusinessException(422, "文件类型不匹配");
        String filename = UUID.randomUUID().toString().replace("-", "") + "." + mime.substring(6);
        String relative = "user_avatar/" + id + "/" + filename;
        var path = web.images.resolve(relative);
        Files.createDirectories(path.getParent());
        file.transferTo(path);
        users.updateAvatar(id, "/images/" + relative);
        return get(id);
    }
}

package com.takeaway.service;

import com.takeaway.dto.auth.LoginRequest;
import com.takeaway.dto.auth.LoginResponse;
import com.takeaway.entity.User;
import com.takeaway.exception.BusinessException;
import com.takeaway.mapper.UserMapper;
import com.takeaway.security.JwtService;
import java.nio.charset.StandardCharsets;
import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class AuthService {
    private final UserMapper users;
    private final JwtService jwtService;
    private final PasswordEncoder encoder;

    public LoginResponse login(LoginRequest req) {
        User user = users.findByPhone(req.phone());
        if (user == null || req.password().getBytes(StandardCharsets.UTF_8).length > 72
                || !encoder.matches(req.password(), user.getPasswordHash())) {
            throw new BusinessException(401, "手机号或密码错误");
        }
        String token = jwtService.createToken(user.getId(), "user");
        return new LoginResponse(token, "bearer", user);
    }
}

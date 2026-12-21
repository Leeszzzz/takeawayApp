package com.takeaway.controller;

import com.takeaway.dto.user.*;
import com.takeaway.entity.User;
import com.takeaway.service.UserService;
import jakarta.validation.Valid;
import java.io.IOException;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

@RestController
@RequiredArgsConstructor
@RequestMapping("/user")
public class UserController {
    private final UserService users;

    @GetMapping
    public List<User> all() {
        return users.all();
    }

    @PostMapping("/register")
    public User register(@Valid @RequestBody RegisterRequest req) {
        return users.register(req);
    }

    @GetMapping("/me")
    public User me(@RequestAttribute long userId) {
        return users.get(userId);
    }

    @PatchMapping("/update-info")
    public User update(@RequestAttribute long userId, @Valid @RequestBody UpdateUserRequest req) {
        return users.update(userId, req);
    }

    @PostMapping("/upload-avatar")
    public User upload(@RequestAttribute long userId, @RequestParam MultipartFile file) throws IOException {
        return users.uploadAvatar(userId, file);
    }
}

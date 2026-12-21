package com.takeaway.controller;

import com.takeaway.dto.auth.*;
import com.takeaway.service.AuthService;
import jakarta.validation.Valid;
import java.util.Map;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
public class AuthController {
    private final AuthService auth;

    @GetMapping("/")
    public Map<String, String> root() {
        return Map.of("version", "1.0");
    }

    @PostMapping("/auth/login")
    public LoginResponse login(@Valid @RequestBody LoginRequest req) {
        return auth.login(req);
    }
}

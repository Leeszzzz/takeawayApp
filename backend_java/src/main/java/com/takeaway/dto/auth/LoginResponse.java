package com.takeaway.dto.auth;

import com.takeaway.entity.User;

public record LoginResponse(String accessToken, String tokenType, User user) {}

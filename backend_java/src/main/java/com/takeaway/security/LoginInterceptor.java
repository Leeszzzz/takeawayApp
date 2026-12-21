package com.takeaway.security;

import com.takeaway.exception.BusinessException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.HandlerInterceptor;

@Component
@RequiredArgsConstructor
public class LoginInterceptor implements HandlerInterceptor {
    private final JwtService jwtService;

    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        String header = request.getHeader("Authorization");
        if (header == null || !header.regionMatches(true, 0, "Bearer ", 0, 7)) {
            throw new BusinessException(401, "未登录");
        }

        // 用户身份来自已验证的令牌，不接受前端传入的用户编号。
        String token = header.substring(7);
        long userId = jwtService.getUserId(token);
        request.setAttribute("userId", userId);
        return true;
    }
}

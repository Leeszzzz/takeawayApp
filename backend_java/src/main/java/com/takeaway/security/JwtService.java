package com.takeaway.security;

import com.auth0.jwt.JWT;
import com.auth0.jwt.JWTVerifier;
import com.auth0.jwt.algorithms.Algorithm;
import com.auth0.jwt.exceptions.JWTVerificationException;
import com.takeaway.exception.BusinessException;
import java.nio.charset.StandardCharsets;
import java.security.SecureRandom;
import java.time.Instant;
import java.time.temporal.ChronoUnit;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

@Service
public class JwtService {
    private final Algorithm algorithm;
    private final JWTVerifier verifier;

    public JwtService(@Value("${app.jwt-secret}") String key) {
        byte[] secret = key.getBytes(StandardCharsets.UTF_8);
        if (key.isBlank()) {
            secret = new byte[32];
            new SecureRandom().nextBytes(secret);
        }
        algorithm = Algorithm.HMAC256(secret);
        verifier = JWT.require(algorithm).withClaimPresence("exp").withClaimPresence("aud").build();
    }

    public String createToken(long id, String role) {
        Instant now = Instant.now();
        return JWT.create()
                .withSubject(Long.toString(id))
                .withClaim("aud", role)
                .withIssuedAt(now)
                .withExpiresAt(now.plus(7, ChronoUnit.DAYS))
                .sign(algorithm);
    }

    public long getUserId(String token) {
        try {
            var jwt = verifier.verify(token);
            if (!"user".equals(jwt.getClaim("aud").asString())) {
                throw new BusinessException(401, "无权访问");
            }
            return Long.parseLong(jwt.getSubject());
        } catch (JWTVerificationException | NumberFormatException e) {
            throw new BusinessException(401, "登录已失效，请重新登录");
        }
    }
}

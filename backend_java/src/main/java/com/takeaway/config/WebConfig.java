package com.takeaway.config;

import com.takeaway.security.LoginInterceptor;
import java.nio.file.Path;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.servlet.config.annotation.*;

@Configuration
public class WebConfig implements WebMvcConfigurer {
    private final LoginInterceptor loginInterceptor;
    public final Path images;

    public WebConfig(@Value("${app.images}") String root, LoginInterceptor loginInterceptor) {
        this.loginInterceptor = loginInterceptor;
        images = Path.of(root).toAbsolutePath().normalize();
    }

    @Bean
    PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder(BCryptPasswordEncoder.BCryptVersion.$2B, 12);
    }

    @Override
    public void addInterceptors(InterceptorRegistry registry) {
        registry.addInterceptor(loginInterceptor)
                .addPathPatterns("/**")
                .excludePathPatterns("/", "/error", "/auth/login", "/user", "/user/register",
                        "/dish/**", "/merchant/**", "/classification", "/images/**");
    }

    @Override
    public void addResourceHandlers(ResourceHandlerRegistry registry) {
        String uri = images.toUri().toASCIIString();
        registry.addResourceHandler("/images/**").addResourceLocations(uri.endsWith("/") ? uri : uri + "/");
    }

    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/**").allowedOriginPatterns("*").allowedMethods("*").allowCredentials(true);
    }
}

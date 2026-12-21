package com.takeaway.exception;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import org.springframework.validation.FieldError;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.method.annotation.MethodArgumentTypeMismatchException;
import org.springframework.web.multipart.support.MissingServletRequestPartException;

@RestControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(org.springframework.dao.DuplicateKeyException.class)
    ResponseEntity<?> duplicate() {
        return error(new BusinessException(400, "记录已存在"));
    }

    @ExceptionHandler(BusinessException.class)
    ResponseEntity<?> error(BusinessException e) {
        var response = ResponseEntity.status(e.status);
        if (e.status == 401) response.header("WWW-Authenticate", "Bearer");
        return response.body(Map.of("detail", e.getMessage()));
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<?> invalid(MethodArgumentNotValidException e) {
        List<Map<String, Object>> details = new ArrayList<>();
        for (FieldError field : e.getFieldErrors()) {
            details.add(Map.of(
                    "loc", List.of("body", field.getField()),
                    "msg", field.getDefaultMessage(),
                    "type", "value_error"
            ));
        }
        return ResponseEntity.status(422).body(Map.of("detail", details));
    }

    @ExceptionHandler({HttpMessageNotReadableException.class, MethodArgumentTypeMismatchException.class,
            MissingServletRequestParameterException.class, MissingServletRequestPartException.class})
    ResponseEntity<?> invalid() {
        return error(new BusinessException(422, "请求参数有误"));
    }
}

package com.takeaway.controller;

import com.takeaway.entity.Classification;
import com.takeaway.service.ClassificationService;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/classification")
public class ClassificationController {
    private final ClassificationService service;

    @GetMapping
    public List<Classification> all() {
        return service.all();
    }
}

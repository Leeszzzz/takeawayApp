package com.takeaway.controller;

import com.takeaway.entity.Dish;
import com.takeaway.service.DishService;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/dish")
public class DishController {
    private final DishService service;

    @GetMapping
    public List<Dish> all() {
        return service.all();
    }

    @GetMapping("/{id}")
    public Dish byId(@PathVariable long id) {
        return service.byId(id);
    }

    @GetMapping("/like")
    public List<Dish> byName(@RequestParam String name) {
        return service.byName(name);
    }

    @GetMapping("/merchant/{merchantId}")
    public List<Dish> byMerchant(@PathVariable long merchantId) {
        return service.byMerchant(merchantId);
    }

    @GetMapping("/classification/{classificationId}")
    public List<Dish> byClassification(@PathVariable long classificationId) {
        return service.byClassification(classificationId);
    }
}

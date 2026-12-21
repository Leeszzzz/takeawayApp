package com.takeaway.controller;

import com.takeaway.entity.Merchant;
import com.takeaway.service.MerchantService;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/merchant")
public class MerchantController {
    private final MerchantService service;

    @GetMapping
    public List<Merchant> all() {
        return service.all();
    }

    @GetMapping("/{id}")
    public Merchant byId(@PathVariable long id) {
        return service.byId(id);
    }
}

package com.takeaway.service;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.takeaway.entity.Dish;
import com.takeaway.mapper.DishMapper;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class DishService {
    private final DishMapper mapper;

    public List<Dish> all() {
        return mapper.selectList(null);
    }

    public Dish byId(long id) {
        return mapper.selectById(id);
    }

    public List<Dish> byName(String name) {
        var query = Wrappers.<Dish>lambdaQuery().like(Dish::getName, name);
        return mapper.selectList(query);
    }

    public List<Dish> byMerchant(long id) {
        var query = Wrappers.<Dish>lambdaQuery().eq(Dish::getMerchantId, id);
        return mapper.selectList(query);
    }

    public List<Dish> byClassification(long id) {
        var query = Wrappers.<Dish>lambdaQuery().eq(Dish::getClassificationId, id);
        return mapper.selectList(query);
    }
}

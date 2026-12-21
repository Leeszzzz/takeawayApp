package com.takeaway.service;

import com.takeaway.entity.Merchant;
import com.takeaway.mapper.MerchantMapper;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class MerchantService {
    private final MerchantMapper mapper;

    public List<Merchant> all() {
        return mapper.selectList(null);
    }

    public Merchant byId(long id) {
        return mapper.selectById(id);
    }
}

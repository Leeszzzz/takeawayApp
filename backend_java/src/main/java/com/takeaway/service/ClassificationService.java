package com.takeaway.service;

import com.takeaway.entity.Classification;
import com.takeaway.mapper.ClassificationMapper;
import java.util.List;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class ClassificationService {
    private final ClassificationMapper mapper;

    public List<Classification> all() {
        return mapper.selectList(null);
    }
}

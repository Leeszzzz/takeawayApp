package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("chat")
public class Chat {
    @TableId
    private Long id;
    private Long userId;
    private String name;
    private Integer archived;
    private Integer count;
}

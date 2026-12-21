package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import com.fasterxml.jackson.annotation.JsonIgnore;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("rider")
public class Rider {
    @TableId
    private Long id;
    private String phone;

    @JsonIgnore
    private String passwordHash;
    private String name;
    private String address;
    private String avatar;
}

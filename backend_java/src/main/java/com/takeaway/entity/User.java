package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import com.fasterxml.jackson.annotation.JsonIgnore;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("`user`")
public class User {
    @TableId
    private Long id;
    private String code;
    private String name;
    private String address;
    private String phone;
    private String avatar;

    @JsonIgnore
    private String passwordHash;
}

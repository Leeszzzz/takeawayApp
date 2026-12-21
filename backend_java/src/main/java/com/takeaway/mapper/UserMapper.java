package com.takeaway.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.takeaway.entity.User;
import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Update;

public interface UserMapper extends BaseMapper<User> {
    @Select("select * from `user` where phone = #{phone} limit 1")
    User findByPhone(String phone);

    // 地址允许设为 null，表示用户主动清空了地址。
    @Update("update `user` set name=#{name}, phone=#{phone}, address=#{address} where id=#{id}")
    void updateProfile(long id, String name, String phone, String address);

    @Update("update `user` set avatar=#{avatar} where id=#{id}")
    void updateAvatar(long id, String avatar);

    // 购物车还不存在时，锁定用户行来避免重复创建购物车。
    @Select("select id from `user` where id = #{userId} for update")
    Long lockById(long userId);
}

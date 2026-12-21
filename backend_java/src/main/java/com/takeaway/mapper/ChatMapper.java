package com.takeaway.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.takeaway.entity.Chat;
import org.apache.ibatis.annotations.Select;
import org.apache.ibatis.annotations.Update;

public interface ChatMapper extends BaseMapper<Chat> {
    @Select("select * from chat where user_id = #{userId} and id = #{id}")
    Chat findOwned(long userId, long id);

    @Update("update chat set name = #{name}, count = count + 1 where user_id = #{userId} and id = #{id}")
    void rename(long userId, long id, String name);

    @Update("update chat set archived = 1 where user_id = #{userId} and id = #{id}")
    void archive(long userId, long id);
}

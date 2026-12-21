package com.takeaway.agent;

import com.takeaway.entity.Dish;
import com.takeaway.service.DishService;
import java.util.List;
import org.springframework.ai.tool.annotation.Tool;

public record DishTools(DishService dishes, ChatStream stream) {
    @Tool(name = "query_dish", description = "查询所有菜品")
    public List<Dish> queryDish() {
        stream.emit("tool_calls", "query_dish");
        return dishes.all();
    }
}

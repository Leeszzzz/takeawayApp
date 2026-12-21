package com.takeaway.repository;

import com.takeaway.dto.chat.MessageResponse;
import java.util.List;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.DriverManagerDataSource;
import org.springframework.jdbc.support.JdbcTransactionManager;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.support.TransactionTemplate;

@Repository
public class MessageRepository {
    private final JdbcTemplate db;
    private final TransactionTemplate transaction;

    public MessageRepository(@Value("${app.history}") String path) {
        var source = new DriverManagerDataSource("jdbc:sqlite:" + path);
        db = new JdbcTemplate(source);
        transaction = new TransactionTemplate(new JdbcTransactionManager(source));
        db.execute("""
                create table if not exists messages (
                    id integer primary key, user_id integer not null, chat_id integer not null,
                    type text not null, content text not null
                )
                """);
        db.execute("create index if not exists conversation on messages(user_id,chat_id,id)");
    }

    public List<MessageResponse> list(long userId, long chatId) {
        return db.query("select type,content from messages where user_id=? and chat_id=? order by id",
                (rs, row) -> new MessageResponse(rs.getString(1), rs.getString(2)), userId, chatId);
    }

    public void save(long userId, long chatId, List<MessageResponse> events) {
        transaction.executeWithoutResult(status -> db.batchUpdate(
                "insert into messages(user_id,chat_id,type,content) values(?,?,?,?)",
                events.stream().map(e -> new Object[]{userId, chatId, e.type(), e.content()}).toList()));
    }
}

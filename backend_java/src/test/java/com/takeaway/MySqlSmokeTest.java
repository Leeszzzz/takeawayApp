package com.takeaway;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.condition.EnabledIfEnvironmentVariable;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;

import java.net.URI;
import java.net.http.*;

import static org.junit.jupiter.api.Assertions.*;

@EnabledIfEnvironmentVariable(named = "MYSQL_SMOKE_TEST", matches = "true")
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT, properties = {
        "server.address=127.0.0.1", "app.history=target/smoke.db", "spring.sql.init.mode=never"
})
class MySqlSmokeTest {
    @Test
    void readOnly(@LocalServerPort int port) throws Exception {
        var client = HttpClient.newHttpClient();
        for (String path : new String[]{"/", "/user", "/merchant", "/classification", "/dish",
                "/images/dishes/芳鲜各地/北京烤鸭.jpg"}) {
            var request = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + path)).GET().build();
            var response = client.send(request, HttpResponse.BodyHandlers.ofByteArray());
            assertEquals(200, response.statusCode(), path);
            assertTrue(response.body().length > 0);
            assertFalse(new String(response.body(), java.nio.charset.StandardCharsets.UTF_8).contains("password_hash"));
        }
    }
}

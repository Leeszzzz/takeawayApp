package com.takeaway;

import com.sun.net.httpserver.HttpServer;
import com.takeaway.security.JwtService;
import org.springframework.beans.factory.annotation.Autowired;
import org.junit.jupiter.api.*;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

import java.io.IOException;
import java.net.*;
import java.net.http.*;
import java.util.UUID;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

import static java.nio.charset.StandardCharsets.UTF_8;
import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT, properties = {
        "server.address=127.0.0.1",
        "spring.datasource.url=jdbc:h2:mem:takeaway;MODE=MySQL;DATABASE_TO_LOWER=TRUE;NON_KEYWORDS=USER;DB_CLOSE_DELAY=-1",
        "spring.datasource.username=sa", "spring.datasource.password=",
        "spring.sql.init.mode=always", "spring.sql.init.schema-locations=file:sql/schema.sql",
        "spring.sql.init.data-locations=classpath:fixtures.sql", "spring.ai.deepseek.api-key=test",
        "app.images=target/test-images"
})
class ApiTest {
    @LocalServerPort int port;
    @Autowired JwtService jwtService;
    private static HttpServer model;
    private static final CountDownLatch modelDisconnected = new CountDownLatch(1);
    private final HttpClient client = HttpClient.newHttpClient();
    private final JsonMapper json = JsonMapper.builder().build();
    private String token;

    @DynamicPropertySource
    static void configure(DynamicPropertyRegistry properties) throws IOException {
        model = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        model.createContext("/", exchange -> {
            String body = new String(exchange.getRequestBody().readAllBytes(), UTF_8);
            boolean streaming = JsonMapper.builder().build().readTree(body).path("stream").asBoolean(false);
            if (streaming && body.contains("disconnect-test")) {
                exchange.getResponseHeaders().set("Content-Type", "text/event-stream");
                exchange.sendResponseHeaders(200, 0);
                byte[] chunk = """
                        data: {"id":"3","model":"test","choices":[{"index":0,"delta":{"role":"assistant","content":"生成中"}}]}

                        """.getBytes(UTF_8);
                try (var out = exchange.getResponseBody()) {
                    for (int i = 0; i < 300; i++) {
                        out.write(chunk);
                        out.flush();
                        Thread.sleep(50);
                    }
                } catch (IOException e) {
                    modelDisconnected.countDown();
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
                return;
            }
            String response;
            if (!streaming) {
                response = """
                        {"id":"title","model":"test","choices":[{"index":0,"message":{"role":"assistant","content":"今日外卖菜品推荐"},"finish_reason":"stop"}]}
                        """;
            } else if (!body.contains("宫保鸡丁")) {
                response = """
                        data: {"id":"1","model":"test","choices":[{"index":0,"delta":{"role":"assistant","tool_calls":[{"index":0,"id":"call_1","type":"function","function":{"name":"query_dish","arguments":"{}"}}]},"finish_reason":"tool_calls"}]}

                        data: [DONE]

                        """;
            } else {
                response = """
                        data: {"id":"2","model":"test","choices":[{"index":0,"delta":{"role":"assistant","reasoning_content":"查询完成"}}]}

                        data: {"id":"2","model":"test","choices":[{"index":0,"delta":{"content":"推荐宫保鸡丁"}}]}

                        data: {"id":"2","model":"test","choices":[{"index":0,"delta":{"content":" 19.95元\\n  微辣"},"finish_reason":"stop"}]}

                        data: [DONE]

                        """;
            }
            exchange.getResponseHeaders().set("Content-Type", streaming ? "text/event-stream" : "application/json");
            byte[] bytes = response.getBytes(UTF_8);
            exchange.sendResponseHeaders(200, bytes.length);
            try (var out = exchange.getResponseBody()) {
                out.write(bytes);
            }
        });
        model.start();
        properties.add("spring.ai.deepseek.base-url", () -> "http://127.0.0.1:" + model.getAddress().getPort());
        String db = "target/" + UUID.randomUUID() + ".db";
        properties.add("app.history", () -> db);
    }

    @AfterAll
    static void close() {
        if (model != null) model.stop(0);
    }

    private String request(String method, String path, String body, int status) throws Exception {
        var req = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + path))
                .timeout(java.time.Duration.ofSeconds(20))
                .header("Content-Type", "application/json")
                .method(method, HttpRequest.BodyPublishers.ofString(body));
        if (token != null) req.header("Authorization", "Bearer " + token);
        var res = client.send(req.build(), HttpResponse.BodyHandlers.ofString(UTF_8));
        assertEquals(status, res.statusCode(), path + " " + res.body());
        assertFalse(res.body().contains("password_hash"));
        assertFalse(res.body().contains("passwordHash"));
        return res.body();
    }

    private JsonNode get(String path) throws Exception {
        return json.readTree(request("GET", path, "", 200));
    }

    private JsonNode post(String path, String body) throws Exception {
        return json.readTree(request("POST", path, body, 200));
    }

    private void login(String phone) throws Exception {
        String body = "{\"phone\":\"" + phone + "\",\"password\":\"12345678\"}";
        assertEquals("用户", post("/user/register", body).get("name").asString());
        request("POST", "/user/register", body, 400);
        token = post("/auth/login", body).get("access_token").asString();
        assertEquals(phone, get("/user/me").get("phone").asString());
    }

    @Test
    void orders() throws Exception {
        request("GET", "/user/me", "", 401);
        request("POST", "/user/register", "{}", 422);
        login("13800001234");
        assertEquals(1, get("/dish/like?name=宫保").size());
        assertEquals(1, get("/dish/merchant/1").size());
        assertEquals(1, get("/dish/classification/1").size());
        assertEquals(1, get("/dish/1").get("classification_id").asInt());
        get("/merchant/1");
        get("/merchant");
        get("/classification");
        get("/user");
        String item = "{\"merchant_id\":1,\"dish_id\":1}";
        post("/order/item/add", item);
        assertEquals(2, post("/order/item/add", item).get(0).get("number").asInt());
        post("/order/item/sub", item);
        var cart = post("/order/order-by-user-merchant", "{\"merchant_id\":1}");
        assertEquals(19.95, cart.get("price_sum").asDouble());
        String id = cart.get("id").asString();
        String order = "{\"order_id\":" + id + "}";
        assertEquals(1, get("/order/" + id).get("status").asInt());
        var itemId = get("/order/" + id + "/item").get(0).get("id");
        assertEquals(1, get("/order/item/byItem/" + itemId).get("number").asInt());
        assertEquals(2, post("/order/submit", order).get("status").asInt());
        assertEquals(1, get("/order/user").get(0).get("items").size());
        assertEquals("null", request("POST", "/order/cancel", order, 200));
        var second = post("/order/item/add", item).get(0).get("order_id");
        assertTrue(post("/order/item/sub", item).isEmpty());
        assertEquals(0, post("/order/cancel", "{\"order_id\":" + second + "}").get("status").asInt());
        login("13800001235");
        assertTrue(get("/order/" + id + "/item").isEmpty());
        assertTrue(get("/order/user").isEmpty());
    }

    @Test
    void chat() throws Exception {
        login("13800001236");
        String id = post("/chat/create", "{\"name\":\"新对话\"}").get("id").asString();
        String msg = "{\"chat_id\":" + id + ",\"msg\":\"有什么菜\"}";
        String stream = request("POST", "/agent/chat", msg, 200);
        assertTrue(stream.contains("event:tool_calls\ndata: query_dish"), stream);
        assertTrue(stream.contains("event:reasoning_content"), stream);
        assertTrue(stream.contains("event:content\ndata: 推荐宫保鸡丁"), stream);
        assertTrue(stream.contains("event:content\ndata:  19.95元\ndata:   微辣\n\n"), stream);
        var saved = get("/agent/messages/" + id);
        assertEquals(4, saved.size());
        assertEquals("推荐宫保鸡丁 19.95元\n  微辣", saved.get(3).get("content").asString());
        request("PATCH", "/chat/name", "{\"name\":\"测试\",\"chat_id\":" + id + "}", 200);
        String title = request("PATCH", "/chat/generate-and-update-name", "{\"chat_id\":" + id + "}", 200);
        assertTrue(title.contains("今日外卖菜品推荐"));
        request("PATCH", "/chat/archive/" + id, "", 200);
        assertTrue(get("/chat").isEmpty());
        login("13800001237");
        request("POST", "/agent/chat", msg, 404);
    }

    @Test
    void disconnectStopsGeneration() throws Exception {
        login("13800001240");
        String id = post("/chat/create", "{\"name\":\"中断测试\"}").get("id").asString();
        String body = "{\"chat_id\":" + id + ",\"msg\":\"disconnect-test\"}";
        var request = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/agent/chat"))
                .header("Authorization", "Bearer " + token)
                .header("Content-Type", "application/json")
                .POST(HttpRequest.BodyPublishers.ofString(body)).build();
        var response = client.send(request, HttpResponse.BodyHandlers.ofLines());
        try (var lines = response.body()) {
            assertEquals("event:content", lines.findFirst().orElseThrow());
        }
        assertTrue(modelDisconnected.await(10, TimeUnit.SECONDS));
        assertTrue(get("/agent/messages/" + id).isEmpty());
    }

    @Test
    void profile() throws Exception {
        login("13800001238");
        request("PATCH", "/user/update-info",
                "{\"name\":\"小李\",\"phone\":\"13800001238\",\"address\":\"北京\"}", 200);
        assertEquals("小李", get("/user/me").get("name").asString());
        request("PATCH", "/user/update-info",
                "{\"name\":\"小李\",\"phone\":\"13800001238\",\"address\":null}", 200);
        assertTrue(get("/user/me").get("address").isNull());
        String prefix = "--boundary\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.png\"\r\n"
                + "Content-Type: image/png\r\n\r\n";
        var bytes = java.util.Base64.getDecoder().decode(
                "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=");
        var upload = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/user/upload-avatar"))
                .header("Authorization", "Bearer " + token)
                .header("Content-Type", "multipart/form-data; boundary=boundary")
                .POST(HttpRequest.BodyPublishers.ofByteArrays(java.util.List.of(
                        prefix.getBytes(UTF_8), bytes, "\r\n--boundary--\r\n".getBytes(UTF_8)))).build();
        assertEquals(200, client.send(upload, HttpResponse.BodyHandlers.discarding()).statusCode());
        String url = get("/user/me").get("avatar").asString();
        var download = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + url)).GET().build();
        assertArrayEquals(bytes, client.send(download, HttpResponse.BodyHandlers.ofByteArray()).body());
    }

    @Test
    void roleAndTokenChecks() throws Exception {
        for (String path : new String[]{"/user/me", "/order/user", "/chat", "/agent/messages/1"}) {
            request("GET", path, "", 401);
        }
        token = jwtService.createToken(1, "merchant");
        assertTrue(request("GET", "/order/user", "", 401).contains("无权访问"));
        token = "invalid";
        assertTrue(request("GET", "/user/me", "", 401).contains("登录已失效"));
        assertEquals(1, get("/dish").size());
    }

    @Test
    void invalidDishDoesNotLeaveAnEmptyCart() throws Exception {
        login("13800001239");
        request("POST", "/order/item/add", "{\"merchant_id\":1,\"dish_id\":999}", 422);
        assertTrue(get("/order/user").isEmpty());
        assertTrue(post("/order/order-by-user-merchant", "{\"merchant_id\":1}").isNull());
    }
}

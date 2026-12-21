START TRANSACTION;
INSERT INTO merchant(code,status,name,address,phone,avatar,password_hash)
VALUES ('10003',0,'芳鲜各地','','',NULL,'disabled');
SET @merchant = LAST_INSERT_ID();

INSERT INTO dish(merchant_id,name,price,image,info,classification_id,type) VALUES
  (@merchant, '安徽臭鳜鱼', 58.00, '/dishes/芳鲜各地/安徽臭鳜鱼.jpg', '徽菜经典，闻着臭吃着香', 0, '安徽'),
  (@merchant, '北京烤鸭', 128.00, '/dishes/芳鲜各地/北京烤鸭.jpg', '外酥里嫩，京城名菜', 0, '北京'),
  (@merchant, '重庆小面', 18.00, '/dishes/芳鲜各地/重庆小面.jpg', '麻辣鲜香，经典街边味', 0, '重庆'),
  (@merchant, '东北锅包肉', 38.00, '/dishes/芳鲜各地/东北锅包肉.jpg', '酸甜酥脆，东北硬菜', 0, '东北'),
  (@merchant, '福建佛跳墙', 168.00, '/dishes/芳鲜各地/福建佛跳墙.jpg', '闽菜之首，用料考究', 0, '福建'),
  (@merchant, '广东早茶', 68.00, '/dishes/芳鲜各地/广东早茶.jpg', '一盅两件，叹早茶', 0, '广东'),
  (@merchant, '广西螺蛳粉', 15.00, '/dishes/芳鲜各地/广西螺蛳粉.jpg', '酸辣鲜爽，柳州味道', 0, '广西'),
  (@merchant, '贵州酸汤鱼', 48.00, '/dishes/芳鲜各地/贵州酸汤鱼.jpg', '酸汤开胃，苗家风味', 0, '贵州'),
  (@merchant, '杭州东坡肉', 42.00, '/dishes/芳鲜各地/杭州东坡肉.jpg', '肥而不腻，江南名菜', 0, '浙江'),
  (@merchant, '江苏松鼠桂鱼', 78.00, '/dishes/芳鲜各地/江苏松鼠桂鱼.jpg', '外脆里嫩，酸甜可口', 0, '江苏'),
  (@merchant, '兰州拉面', 20.00, '/dishes/芳鲜各地/兰州拉面.jpg', '一清二白三红四绿五黄', 0, '甘肃'),
  (@merchant, '山西刀削面', 18.00, '/dishes/芳鲜各地/山西刀削面.jpg', '刀功精湛，面香四溢', 0, '山西'),
  (@merchant, '上海小笼包', 28.00, '/dishes/芳鲜各地/上海小笼包.jpg', '皮薄汤多，沪上经典', 0, '上海'),
  (@merchant, '四川火锅', 98.00, '/dishes/芳鲜各地/四川火锅.jpg', '麻辣鲜香，巴蜀之魂', 0, '四川'),
  (@merchant, '天津狗不理包子', 25.00, '/dishes/芳鲜各地/天津狗不理包子.jpg', '百年传承，皮薄馅大', 0, '天津'),
  (@merchant, '武汉热干面', 12.00, '/dishes/芳鲜各地/武汉热干面.jpg', '芝麻酱香，过早必备', 0, '湖北'),
  (@merchant, '西安肉夹馍', 16.00, '/dishes/芳鲜各地/西安肉夹馍.jpg', '馍酥肉烂，关中名吃', 0, '陕西'),
  (@merchant, '新疆烤羊肉串', 35.00, '/dishes/芳鲜各地/新疆烤羊肉串.jpg', '孜然飘香，草原风味', 0, '新疆'),
  (@merchant, '云南过桥米线', 32.00, '/dishes/芳鲜各地/云南过桥米线.jpg', '汤鲜料足，滇味一绝', 0, '云南'),
  (@merchant, '长沙臭豆腐', 10.00, '/dishes/芳鲜各地/长沙臭豆腐.jpg', '闻着臭吃着香，湘味小吃', 0, '湖南');
COMMIT;

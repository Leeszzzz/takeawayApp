import pymysql

conn = pymysql.connect(
    host='localhost', port=3306, user='root', password='123123123',
    database='takeaway_db', cursorclass=pymysql.cursors.DictCursor
)
cur = conn.cursor()

# Alter type column to varchar for province names
cur.execute("ALTER TABLE dish MODIFY COLUMN type VARCHAR(20) DEFAULT ''")

# Insert merchant
cur.execute(
    "INSERT INTO merchant (code, status, name, address, phone, avatar) "
    "VALUES (%s, %s, %s, %s, %s, %s)",
    ('10003', 0, '芳鲜各地', '', '', None)
)
merchant_id = cur.lastrowid
print(f'Merchant ID: {merchant_id}')

dishes = [
    ('安徽臭鳜鱼', 58.00, '安徽', '徽菜经典，闻着臭吃着香'),
    ('北京烤鸭', 128.00, '北京', '外酥里嫩，京城名菜'),
    ('重庆小面', 18.00, '重庆', '麻辣鲜香，经典街边味'),
    ('东北锅包肉', 38.00, '东北', '酸甜酥脆，东北硬菜'),
    ('福建佛跳墙', 168.00, '福建', '闽菜之首，用料考究'),
    ('广东早茶', 68.00, '广东', '一盅两件，叹早茶'),
    ('广西螺蛳粉', 15.00, '广西', '酸辣鲜爽，柳州味道'),
    ('贵州酸汤鱼', 48.00, '贵州', '酸汤开胃，苗家风味'),
    ('杭州东坡肉', 42.00, '浙江', '肥而不腻，江南名菜'),
    ('江苏松鼠桂鱼', 78.00, '江苏', '外脆里嫩，酸甜可口'),
    ('兰州拉面', 20.00, '甘肃', '一清二白三红四绿五黄'),
    ('山西刀削面', 18.00, '山西', '刀功精湛，面香四溢'),
    ('上海小笼包', 28.00, '上海', '皮薄汤多，沪上经典'),
    ('四川火锅', 98.00, '四川', '麻辣鲜香，巴蜀之魂'),
    ('天津狗不理包子', 25.00, '天津', '百年传承，皮薄馅大'),
    ('武汉热干面', 12.00, '湖北', '芝麻酱香，过早必备'),
    ('西安肉夹馍', 16.00, '陕西', '馍酥肉烂，关中名吃'),
    ('新疆烤羊肉串', 35.00, '新疆', '孜然飘香，草原风味'),
    ('云南过桥米线', 32.00, '云南', '汤鲜料足，滇味一绝'),
    ('长沙臭豆腐', 10.00, '湖南', '闻着臭吃着香，湘味小吃'),
]

base_path = '/dishes/芳鲜各地'
for name, price, province, info in dishes:
    image = f'{base_path}/{name}.jpg'
    cur.execute(
        "INSERT INTO dish (merchant_id, name, price, image, info, classification_id, type) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (merchant_id, name, price, image, info, 0, province)
    )

conn.commit()
print(f'Inserted {len(dishes)} dishes for 芳鲜各地 (merchant_id={merchant_id})')
conn.close()

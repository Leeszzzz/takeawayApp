CREATE TABLE `user` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) NOT NULL,
  `name` varchar(20) NOT NULL,
  `address` varchar(50) DEFAULT NULL,
  `phone` varchar(20) NOT NULL UNIQUE,
  `avatar` varchar(200) DEFAULT NULL,
  `password_hash` varchar(100) NOT NULL DEFAULT '',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `merchant` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(20) NOT NULL,
  `status` tinyint NOT NULL DEFAULT '0',
  `name` varchar(20) NOT NULL,
  `address` varchar(50) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `avatar` varchar(200) DEFAULT NULL,
  `password_hash` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `rider` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `phone` varchar(20) NOT NULL UNIQUE,
  `password_hash` varchar(100) NOT NULL,
  `name` varchar(20) DEFAULT NULL,
  `address` varchar(50) NOT NULL,
  `avatar` varchar(200) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `classification` (
  `id` int NOT NULL,
  `name` varchar(20) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `dish` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `merchant_id` bigint NOT NULL,
  `name` varchar(20) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `image` varchar(200) DEFAULT NULL,
  `info` varchar(200) DEFAULT NULL,
  `classification_id` int DEFAULT '0',
  `type` varchar(20) DEFAULT '',
  PRIMARY KEY (`id`),
  KEY `idx_dish_merchant_id` (`merchant_id`),
  CONSTRAINT `dish_ibfk_1` FOREIGN KEY (`merchant_id`) REFERENCES `merchant` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `order_info` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `status` tinyint NOT NULL DEFAULT '1',
  `user_id` bigint NOT NULL,
  `merchant_id` bigint NOT NULL,
  `price_sum` decimal(10,2) NOT NULL DEFAULT '0.00',
  `create_time` bigint DEFAULT NULL,
  `submit_time` bigint DEFAULT NULL,
  `rider_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_order_info_user_id` (`user_id`),
  KEY `idx_order_info_merchant_id` (`merchant_id`),
  KEY `idx_order_info_rider_id` (`rider_id`),
  CONSTRAINT `order_info_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`),
  CONSTRAINT `order_info_ibfk_2` FOREIGN KEY (`merchant_id`) REFERENCES `merchant` (`id`),
  CONSTRAINT `order_info_ibfk_3` FOREIGN KEY (`rider_id`) REFERENCES `rider` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `order_item` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `order_id` bigint NOT NULL,
  `dish_id` bigint NOT NULL,
  `dish_name` varchar(20) NOT NULL,
  `dish_price` decimal(10,2) NOT NULL,
  `number` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_order_item_order_id` (`order_id`),
  KEY `idx_order_item_dish_id` (`dish_id`),
  CONSTRAINT `order_item_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `order_info` (`id`),
  CONSTRAINT `order_item_ibfk_2` FOREIGN KEY (`dish_id`) REFERENCES `dish` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `chat` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `name` varchar(200) DEFAULT NULL,
  `archived` tinyint(1) NOT NULL DEFAULT '0',
  `count` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `idx_chat_user_id` (`user_id`),
  CONSTRAINT `chat_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `option_group` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `dish_id` bigint NOT NULL,
  `name` varchar(50) NOT NULL,
  `type` int NOT NULL DEFAULT '1',
  `max_select` int NOT NULL DEFAULT '1',
  `min_select` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `idx_option_group_dish_id` (`dish_id`),
  CONSTRAINT `option_group_ibfk_1` FOREIGN KEY (`dish_id`) REFERENCES `dish` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `option_item` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` bigint NOT NULL,
  `name` varchar(20) NOT NULL,
  `price_delta` decimal(10,2) NOT NULL DEFAULT '0.00',
  `selected` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `idx_option_item_group_id` (`group_id`),
  CONSTRAINT `option_item_ibfk_1` FOREIGN KEY (`group_id`) REFERENCES `option_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `dish_option_group` (
  `dish_id` bigint NOT NULL,
  `group_id` bigint NOT NULL,
  PRIMARY KEY (`dish_id`,`group_id`),
  KEY `idx_dish_option_group_group_id` (`group_id`),
  CONSTRAINT `dish_option_group_ibfk_1` FOREIGN KEY (`dish_id`) REFERENCES `dish` (`id`),
  CONSTRAINT `dish_option_group_ibfk_2` FOREIGN KEY (`group_id`) REFERENCES `option_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE DATABASE IF NOT EXISTS de03_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE de03_db;

CREATE TABLE IF NOT EXISTS `user` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `user` (name) VALUES
('Tran Truong Hoang Nhan'),
('Nguyen Van An'),
('Le Thi Binh'),
('Pham Minh Cuong');

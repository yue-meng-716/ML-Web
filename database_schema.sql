-- 鸢尾花分类预测系统数据库表结构

-- 创建数据库（如果不存在）
-- 注意：创建数据库需要超级用户权限，通常在生产环境中由管理员创建
-- CREATE DATABASE iris_db;

-- 切换到 iris_db 数据库
-- \c iris_db;

-- 创建预测记录表
CREATE TABLE IF NOT EXISTS iris_predictions (
    id SERIAL PRIMARY KEY,
    sepal_length FLOAT NOT NULL,
    sepal_width FLOAT NOT NULL,
    petal_length FLOAT NOT NULL,
    petal_width FLOAT NOT NULL,
    prediction VARCHAR(50) NOT NULL,
    confidence FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建索引以提高查询性能
CREATE INDEX idx_iris_predictions_created_at ON iris_predictions(created_at DESC);
CREATE INDEX idx_iris_predictions_prediction ON iris_predictions(prediction);

-- 添加表注释
COMMENT ON TABLE iris_predictions IS '鸢尾花分类预测记录表';
COMMENT ON COLUMN iris_predictions.sepal_length IS '萼片长度 (cm)';
COMMENT ON COLUMN iris_predictions.sepal_width IS '萼片宽度 (cm)';
COMMENT ON COLUMN iris_predictions.petal_length IS '花瓣长度 (cm)';
COMMENT ON COLUMN iris_predictions.petal_width IS '花瓣宽度 (cm)';
COMMENT ON COLUMN iris_predictions.prediction IS '预测的鸢尾花品种';
COMMENT ON COLUMN iris_predictions.confidence IS '预测置信度 (0-1)';
COMMENT ON COLUMN iris_predictions.created_at IS '记录创建时间';

-- 可选：创建用户活动统计表（扩展功能）
-- CREATE TABLE IF NOT EXISTS user_sessions (
--     id SERIAL PRIMARY KEY,
--     session_id VARCHAR(100) UNIQUE NOT NULL,
--     ip_address INET,
--     user_agent TEXT,
--     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
-- );
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role VARCHAR(20) DEFAULT 'farmer'
);

CREATE TABLE plots (
    plot_id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(user_id) ON DELETE CASCADE,
    name VARCHAR(100),
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    area FLOAT NOT NULL, -- in hectares
    geom GEOMETRY(Point, 4326) -- PostGIS spatial column
);

CREATE TABLE soil_metrics (
    metric_id SERIAL PRIMARY KEY,
    plot_id INTEGER REFERENCES plots(plot_id) ON DELETE CASCADE,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    soil_ph FLOAT,
    nitrogen FLOAT,
    phosphorus FLOAT,
    potassium FLOAT,
    humidity FLOAT,
    rainfall FLOAT
);

CREATE TABLE crop_cycles (
    cycle_id SERIAL PRIMARY KEY,
    plot_id INTEGER REFERENCES plots(plot_id) ON DELETE CASCADE,
    crop_name VARCHAR(100),
    sowing_date DATE,
    harvest_date DATE
);
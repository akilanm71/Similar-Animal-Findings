CREATE TABLE IF NOT EXISTS observations (

    observation_id BIGINT PRIMARY KEY,

    species_name TEXT,

    scientific_name TEXT,

    observed_on DATE,

    latitude DOUBLE PRECISION,

    longitude DOUBLE PRECISION,

    quality_grade TEXT,

    image_url TEXT,

    image_path TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
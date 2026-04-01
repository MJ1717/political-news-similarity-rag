-- schema.sql
-- This file sets up the database structure for the project.
-- Run it once after the container is running to create the table.

-- Enable the pgvector extension so PostgreSQL understands vector columns.
-- IF NOT EXISTS means it is safe to run this file more than once.
CREATE EXTENSION IF NOT EXISTS vector;

-- Create the articles table to store all article data and embeddings.
-- IF NOT EXISTS means re-running this file won't break anything.
CREATE TABLE IF NOT EXISTS articles (
    -- Unique identifier for each article, e.g. "politics_001"
    id            TEXT PRIMARY KEY,

    -- The article headline
    title         TEXT NOT NULL,

    -- The news publisher, e.g. "Reuters"
    source        TEXT,

    -- Publication date in ISO format, e.g. "2026-03-18"
    date          DATE,

    -- Link to the original article
    url           TEXT,

    -- Full cleaned text of the article (can be long, TEXT handles that)
    original_text TEXT,

    -- Short factual summary, one to three sentences
    summary       TEXT,

    -- Topic label from the fixed set, e.g. "Foreign policy"
    topic         TEXT,

    -- The embedding vector for the summary.
    -- 384 is the output dimension of the all-MiniLM-L6-v2 model used in Step 4.
    -- Each article summary becomes a list of 384 numbers representing its meaning.
    summary_embedding VECTOR(384)
);

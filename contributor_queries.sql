CREATE TABLE Contributors (
    contributor_id INT PRIMARY KEY,
    full_name VARCHAR(100),
    primary_skill VARCHAR(50),
    accuracy_score DECIMAL(4, 2)
);

INSERT INTO Contributors VALUES
(101, 'Sonu Giri', 'Python & C++', 98.50),
(102, 'Amit Kumar', 'Java', 95.20);

SELECT full_name, primary_skill, accuracy_score
FROM Contributors
WHERE accuracy_score > 96.00;

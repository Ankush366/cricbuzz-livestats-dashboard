USE cricbuzz_db;

CREATE TABLE teams (
    team_id INT AUTO_INCREMENT PRIMARY KEY,
    team_name VARCHAR(100) NOT NULL,
    country VARCHAR(100)
);

CREATE TABLE venues (
    venue_id INT AUTO_INCREMENT PRIMARY KEY,
    venue_name VARCHAR(150) NOT NULL,
    city VARCHAR(100),
    country VARCHAR(100),
    capacity INT
);

CREATE TABLE series (
    series_id INT AUTO_INCREMENT PRIMARY KEY,
    series_name VARCHAR(150),
    match_type VARCHAR(50),
    host_country VARCHAR(100),
    start_date DATE,
    total_matches INT
);

CREATE TABLE players (
    player_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    team_id INT,
    playing_role VARCHAR(100),
    batting_style VARCHAR(100),
    bowling_style VARCHAR(100),
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);

CREATE TABLE matches (
    match_id INT AUTO_INCREMENT PRIMARY KEY,
    series_id INT,
    venue_id INT,
    team1_id INT,
    team2_id INT,
    winner_team_id INT,
    match_desc VARCHAR(255),
    match_date DATE,
    FOREIGN KEY (series_id) REFERENCES series(series_id),
    FOREIGN KEY (venue_id) REFERENCES venues(venue_id),
    FOREIGN KEY (team1_id) REFERENCES teams(team_id),
    FOREIGN KEY (team2_id) REFERENCES teams(team_id),
    FOREIGN KEY (winner_team_id) REFERENCES teams(team_id)
);

CREATE TABLE batting_stats (
    batting_id INT AUTO_INCREMENT PRIMARY KEY,
    player_id INT,
    match_id INT,
    runs INT,
    balls INT,
    fours INT,
    sixes INT,
    strike_rate DECIMAL(5,2),
    FOREIGN KEY (player_id) REFERENCES players(player_id),
    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);

CREATE TABLE bowling_stats (
    bowling_id INT AUTO_INCREMENT PRIMARY KEY,
    player_id INT,
    match_id INT,
    overs DECIMAL(4,1),
    runs_given INT,
    wickets INT,
    economy DECIMAL(5,2),
    FOREIGN KEY (player_id) REFERENCES players(player_id),
    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);
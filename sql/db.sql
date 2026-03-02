CREATE DATABASE IF NOT EXISTS ideators;
USE ideators;
drop database ideators;
CREATE DATABASE IF NOT EXISTS ideators;
USE ideators;
CREATE TABLE IF NOT EXISTS Users (
  UserID VARCHAR(10) PRIMARY KEY,
  Name VARCHAR(100) NOT NULL,
  Email VARCHAR(100) UNIQUE NOT NULL,
  Password VARCHAR(255) NOT NULL
);
CREATE TABLE IF NOT EXISTS DetectionEvent (
  EventID VARCHAR(10) PRIMARY KEY,
  Timestamp DATETIME NOT NULL,
  AnimalType VARCHAR(50) NOT NULL,
  Distance VARCHAR(20),
  ProximityLevel VARCHAR(20),
  PredictedBehaviour VARCHAR(50),
  Location VARCHAR(100),
  Snapshot VARCHAR(255),
  UserID VARCHAR(10),
  CONSTRAINT fk_event_user FOREIGN KEY (UserID) REFERENCES users(UserID)
);
CREATE TABLE IF NOT EXISTS Alert (
  AlertID VARCHAR(10) PRIMARY KEY,
  Message VARCHAR(255) NOT NULL,
  EventID VARCHAR(10),
  CONSTRAINT fk_alert_event FOREIGN KEY (EventID) REFERENCES DetectionEvent(EventID)
);

CREATE TABLE IF NOT EXISTS Views (
  EventID VARCHAR(10),
  UserID VARCHAR(10),
  PRIMARY KEY (EventID, UserID),
  CONSTRAINT fk_views_event FOREIGN KEY (EventID) REFERENCES DetectionEvent(EventID),
  CONSTRAINT fk_views_user  FOREIGN KEY (UserID) REFERENCES users(UserID)
);
show tables;
select * from Users;
select * from Users;
select * from users;
select * from DetectionEvent;
USE ideators;
select * from users;
show tables;
select * from DetectionEvent;
show databases;
USE ideators;
show tables;
select * from DetectionEvent;
select * from DetectionEvent;
select * from Users;
INSERT INTO DetectionEvent 
(EventID, Timestamp, AnimalType, Distance, ProximityLevel, PredictedBehaviour, Location, Snapshot, UserID)
VALUES
('E001', NOW(), 'Elephant', '10 meters', 'High', 'Likely to cross', 'Wilpattu', 'elephant.jpeg', NULL);
select * from DetectionEvent;
USE ideators;

DROP TABLE IF EXISTS Views;
DROP TABLE IF EXISTS Alert;
DROP TABLE IF EXISTS DetectionEvent;
DROP TABLE IF EXISTS Users;

CREATE TABLE Users (
  UserID VARCHAR(10) PRIMARY KEY,
  Name VARCHAR(100) NOT NULL,
  Email VARCHAR(100) UNIQUE NOT NULL,
  Password VARCHAR(255) NOT NULL
);

CREATE TABLE DetectionEvent (
  EventID VARCHAR(10) PRIMARY KEY,
  Timestamp DATETIME NOT NULL,
  AnimalType VARCHAR(50) NOT NULL,
  Distance VARCHAR(20),
  ProximityLevel VARCHAR(20),
  PredictedBehaviour VARCHAR(50),
  Location VARCHAR(100),
  Snapshot VARCHAR(255),
  UserID VARCHAR(10),
  FOREIGN KEY (UserID) REFERENCES Users(UserID)
);

CREATE TABLE Alert (
  AlertID VARCHAR(10) PRIMARY KEY,
  Message VARCHAR(255) NOT NULL,
  EventID VARCHAR(10),
  FOREIGN KEY (EventID) REFERENCES DetectionEvent(EventID)
);

CREATE TABLE Views (
  EventID VARCHAR(10),
  UserID VARCHAR(10),
  PRIMARY KEY (EventID, UserID),
  FOREIGN KEY (EventID) REFERENCES DetectionEvent(EventID),
  FOREIGN KEY (UserID) REFERENCES Users(UserID)
);
show tables;
select * from Users;
describe table Users;
SELECT * FROM Users;
SELECT * FROM detectionevent;
SELECT * FROM DetectionEvent;
USE ideators;

DROP TABLE IF EXISTS Views;
DROP TABLE IF EXISTS Alert;
DROP TABLE IF EXISTS DetectionEvent;
DROP TABLE IF EXISTS Users;

CREATE TABLE User (
  UserID VARCHAR(10) PRIMARY KEY,
  Name VARCHAR(100) NOT NULL,
  Email VARCHAR(100) UNIQUE NOT NULL,
  Password VARCHAR(255) NOT NULL
);

CREATE TABLE DetectionEvent (
  EventID VARCHAR(10) PRIMARY KEY,
  Timestamp DATETIME NOT NULL,
  AnimalType VARCHAR(50) NOT NULL,
  Distance VARCHAR(20),
  ProximityLevel VARCHAR(20),
  PredictedBehaviour VARCHAR(50),
  Location VARCHAR(100),
  Snapshot VARCHAR(255),
  UserID VARCHAR(10),
  FOREIGN KEY (UserID) REFERENCES User(UserID)
);

CREATE TABLE Alert (
  AlertID VARCHAR(10) PRIMARY KEY,
  Message VARCHAR(255) NOT NULL,
  EventID VARCHAR(10),
  FOREIGN KEY (EventID) REFERENCES DetectionEvent(EventID)
);

CREATE TABLE Views (
  EventID VARCHAR(10),
  UserID VARCHAR(10),
  PRIMARY KEY (EventID, UserID),
  FOREIGN KEY (EventID) REFERENCES DetectionEvent(EventID),
  FOREIGN KEY (UserID) REFERENCES User(UserID)
);
show tables;
SELECT * FROM DetectionEvent;
SELECT * FROM User;
SELECT * FROM User;
SELECT * FROM DetectionEvent;
USE ideators;
show tables;
SELECT * FROM User;
SELECT * FROM DetectionEvent;






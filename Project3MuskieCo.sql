DROP DATABASE IF EXISTS MuskieCo;

CREATE DATABASE IF NOT EXISTS MuskieCo;
USE MuskieCo;


CREATE TABLE Store (
    StoreID      INT UNSIGNED AUTO_INCREMENT,
    PhoneNumber  VARCHAR(12),
    StoreAddress VARCHAR(80) NOT NULL,
    IsStoreActive BOOLEAN DEFAULT 1,
    PRIMARY KEY (StoreID),
    CONSTRAINT Check_Store_Phone CHECK (PhoneNumber LIKE '___-___-____')
);

CREATE TABLE Staff (
    StaffID          INT UNSIGNED AUTO_INCREMENT,
    Name             VARCHAR(30) NOT NULL,
    Age              SMALLINT UNSIGNED,
    HomeAddress      VARCHAR(50),
    JobTitle         VARCHAR(15),
    PhoneNumber      VARCHAR(12),
    EmailAddress     VARCHAR(50),
    TimeOfEmployment DATE,
    isActive BOOLEAN DEFAULT 1,
    PRIMARY KEY (StaffID),
    CONSTRAINT Check_Staff_Phone CHECK (PhoneNumber LIKE '___-___-____'),
    CONSTRAINT Check_Staff_Email CHECK (EmailAddress LIKE '%@%._%')
);


CREATE TABLE Customer (
    CustomerID INT UNSIGNED AUTO_INCREMENT,
    PRIMARY KEY (CustomerID)
);


CREATE TABLE Member (
    CustomerID        INT UNSIGNED NOT NULL,
    FirstName         VARCHAR(20) NOT NULL,
    LastName          VARCHAR(20) NOT NULL,
    Email             VARCHAR(50) UNIQUE, -- only one member per email
    Phone             VARCHAR(12),
    Address           VARCHAR(50),
    ActiveStatus      BOOLEAN,
    SignUpDate        DATE,
    SignedUpAtStoreID INT UNSIGNED,
    AssistsStaffID    INT UNSIGNED,
    PRIMARY KEY (CustomerID),
    FOREIGN KEY (CustomerID)        REFERENCES Customer(CustomerID),
    FOREIGN KEY (SignedUpAtStoreID) REFERENCES Store(StoreID) ON DELETE CASCADE,
    FOREIGN KEY (AssistsStaffID)    REFERENCES Staff(StaffID),
    CONSTRAINT Check_Member_Phone CHECK (Phone LIKE '___-___-____'),
    CONSTRAINT Check_Member_Email CHECK (Email LIKE '%@%._%')
);


CREATE TABLE Transaction (
    TransactionID    INT UNSIGNED AUTO_INCREMENT,
    PurchaseDate     DATE,
    TotalPrice       DECIMAL(10,2),
    OccuredAtStoreID INT UNSIGNED,
    BuysCustomerID   INT UNSIGNED,
    RangUpStaffID    INT UNSIGNED,
    PRIMARY KEY (TransactionID),
    FOREIGN KEY (OccuredAtStoreID) REFERENCES Store(StoreID) ON DELETE CASCADE,
    FOREIGN KEY (BuysCustomerID)   REFERENCES Customer(CustomerID),
    FOREIGN KEY (RangUpStaffID)    REFERENCES Staff(StaffID),
    CONSTRAINT Check_Transaction_Total CHECK (TotalPrice >= 0)
);

CREATE TABLE ProductName (
    MerchProductID INT UNSIGNED AUTO_INCREMENT,
    Name VARCHAR(80) NOT NULL,
    PRIMARY KEY (MerchProductID)
);


CREATE TABLE ItemQuantity (
    TransactionID  INT UNSIGNED,
    ItemQuantityID INT UNSIGNED AUTO_INCREMENT,
    Quantity       INT UNSIGNED,
    MerchProductID INT UNSIGNED,
    StoreID 	   INT UNSIGNED,
    PRIMARY KEY (ItemQuantityID, TransactionID),
    FOREIGN KEY (TransactionID)  REFERENCES Transaction(TransactionID),
    FOREIGN KEY (MerchProductID) REFERENCES ProductName(MerchProductID),
    FOREIGN KEY (StoreID) REFERENCES Store(StoreID)
);

CREATE TABLE Merchandise (
    StoreID         INT UNSIGNED,
    ProductID       INT UNSIGNED,
    QuantityInStock INT UNSIGNED,
    BuyPrice        DECIMAL(10,2),
    SellPrice       DECIMAL(10,2),
    isActive		BOOLEAN DEFAULT 1,
    PRIMARY KEY (StoreID, ProductID),
    FOREIGN KEY (StoreID)   REFERENCES Store(StoreID) ON DELETE CASCADE,
    FOREIGN KEY (ProductID) REFERENCES ProductName(MerchProductID),
    CONSTRAINT Check_Merch_BuyPrice  CHECK (BuyPrice >= 0),
    CONSTRAINT Check_Merch_SellPrice CHECK (SellPrice >= 0)
);

CREATE TABLE Discount (
    StoreID       INT UNSIGNED,
    ProductID     INT UNSIGNED,
    DiscountPrice DECIMAL(10,2),
    PRIMARY KEY (StoreID, ProductID),
    FOREIGN KEY (StoreID, ProductID) REFERENCES Merchandise(StoreID, ProductID) ON DELETE CASCADE,
    CONSTRAINT Check_Discount_Price CHECK (DiscountPrice >= 0)
);

CREATE TABLE Manages (
    StoreID INT UNSIGNED,
    StaffID INT UNSIGNED,
    PRIMARY KEY (StoreID, StaffID),
    FOREIGN KEY (StoreID) REFERENCES Store(StoreID) ON DELETE CASCADE,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID)
);

CREATE TABLE StaffWorksAtStore (
    StoreID INT UNSIGNED,
    StaffID INT UNSIGNED,
    PRIMARY KEY (StoreID, StaffID),
    FOREIGN KEY (StoreID) REFERENCES Store(StoreID) ON DELETE CASCADE,
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID)
);

-- SAMPLE DATA

INSERT INTO Store (StoreID, PhoneNumber, StoreAddress) VALUES
(1, '513-555-0101', '100 Main St, Cincinnati, OH'),
(2, '513-555-0102', '250 Vine St, Cincinnati, OH'),
(3, '859-555-0103', '77 Madison Ave, Covington, KY'),
(4, '937-555-0104', '412 Wayne Ave, Dayton, OH'),
(5, '614-555-0105', '900 High St, Columbus, OH');

INSERT INTO Staff (StaffID, Name, Age, HomeAddress, JobTitle, PhoneNumber, EmailAddress, TimeOfEmployment) VALUES
(1, 'Alice Johnson', 38, '14 Oak Ln, Cincinnati, OH',  'Store Manager', '513-555-0111', 'alice.johnson@muskieco.com', '2019-04-01'),
(2, 'Brian Smith',   45, '82 Pine St, Cincinnati, OH', 'Store Manager', '513-555-0112', 'brian.smith@muskieco.com',   '2017-09-15'),
(3, 'Carla Gomez',   29, '5 River Rd, Covington, KY',  'Store Manager', '859-555-0113', 'carla.gomez@muskieco.com',   '2021-02-10'),
(4, 'David Lee',     24, '301 Elm St, Dayton, OH',     'Assistant Mgr', '937-555-0114', 'david.lee@muskieco.com',      '2023-06-20'),
(5, 'Emily Chen',    33, '67 Lake Dr, Columbus, OH',   'Cashier',       '614-555-0115', 'emily.chen@muskieco.com',     '2022-11-05');

INSERT INTO Customer (CustomerID) VALUES
(1), (2), (3), (4), (5);

INSERT INTO Member (CustomerID, FirstName, LastName, Email, Phone, Address, ActiveStatus, SignUpDate, SignedUpAtStoreID, AssistsStaffID) VALUES
(1, 'Noah',   'Carter', 'noah.carter@example.com',   '513-555-0201', '12 Elm St, Cincinnati, OH',  TRUE,  '2025-03-14', 1, 1),
(2, 'Olivia', 'Reed',   'olivia.reed@example.com',   '513-555-0202', '48 Park Ave, Cincinnati, OH', TRUE,  '2025-05-02', 2, 2),
(3, 'Liam',   'Foster', 'liam.foster@example.com',   '859-555-0203', '9 Bridge St, Covington, KY', FALSE, '2024-11-21', 3, 3),
(4, 'Emma',   'Brooks', 'emma.brooks@example.com',   '937-555-0204', '230 Main St, Dayton, OH',    TRUE,  '2026-01-08', 4, 4),
(5, 'Mason',  'Hughes', 'mason.hughes@example.com',  '513-555-0205', '77 Hill Rd, Cincinnati, OH', TRUE,  '2026-02-17', 1, 1);

INSERT INTO ProductName (MerchProductID, Name) VALUES
(1, 'Muskie Logo T-Shirt'),
(2, 'Fishing Rod 7ft'),
(3, 'Tackle Box'),
(4, 'Braided Line 30lb'),
(5, 'Topwater Lure');

INSERT INTO `Transaction` (TransactionID, PurchaseDate, TotalPrice, OccuredAtStoreID, BuysCustomerID, RangUpStaffID) VALUES
(1, '2026-09-05', 39.98, 1, 1, 1),
(2, '2026-09-12', 29.99, 2, 2, 2),
(3, '2026-09-20', 44.97, 3, 3, 3),
(4, '2026-10-01', 23.98, 4, 4, 4),
(5, '2026-10-10', 69.99, 1, 5, 1);

INSERT INTO ItemQuantity (TransactionID, ItemQuantityID, Quantity, MerchProductID, StoreID) VALUES
(1, 1, 2, 1, 1),
(2, 1, 1, 3, 2),
(3, 1, 3, 4, 3),
(4, 1, 2, 5, 4),
(5, 1, 1, 2, 1);

INSERT INTO Merchandise (StoreID, ProductID, QuantityInStock, BuyPrice, SellPrice) VALUES
(1, 1, 50,  8.00, 19.99),
(1, 2, 20, 35.00, 79.99),
(2, 3, 15, 12.50, 29.99),
(3, 4, 100, 6.00, 14.99),
(4, 5, 60,  4.25, 11.99),
(2, 2, 50,  5.00, 12.99);

INSERT INTO Discount (StoreID, ProductID, DiscountPrice) VALUES
(1, 1, 16.99),
(1, 2, 69.99),
(2, 3, 24.99),
(3, 4, 12.99),
(4, 5,  9.99);

INSERT INTO Manages (StoreID, StaffID) VALUES
(1, 1),
(2, 2),
(3, 3),
(4, 4),
(5, 4);

INSERT INTO StaffWorksAtStore (StoreID, StaffID) VALUES
(1, 1),
(2, 2),
(3, 3),
(4, 4),
(4, 5);

-- PROJECT 3

CREATE VIEW CashierProductView AS
SELECT StoreID, ProductID, QuantityInStock, SellPrice
FROM Merchandise;

CREATE VIEW CashierMemberView AS
SELECT CustomerID, FirstName, LastName, Email, Phone, ActiveStatus
FROM Member;

CREATE VIEW MemberStoreView AS
SELECT StoreID, StoreAddress, PhoneNumber
FROM Store;

CREATE VIEW CashierProductDetailsView AS
SELECT P.Name, M.StoreID, M.QuantityInStock, M.SellPrice
FROM Merchandise M
JOIN ProductName P ON M.ProductID = P.MerchProductID
WHERE M.isActive = TRUE;

CREATE VIEW MemberPurchaseHistoryView AS
SELECT M.CustomerID, M.FirstName, M.LastName, T.TransactionID, T.PurchaseDate, T.TotalPrice, S.StoreAddress
FROM Member M
JOIN `Transaction` T ON M.CustomerID = T.BuysCustomerID
JOIN Store S ON T.OccuredAtStoreID = S.StoreID;

CREATE USER 'cashier'@'localhost'
IDENTIFIED BY 'Cashier123!';

CREATE USER 'member'@'localhost'
IDENTIFIED BY 'Member123!';

-- Cashier permissions
GRANT SELECT, INSERT, UPDATE
ON MuskieCo.Member
TO 'cashier'@'localhost';

GRANT SELECT, INSERT
ON MuskieCo.Transaction
TO 'cashier'@'localhost';

-- Member permissions
GRANT SELECT
ON MuskieCo.CashierProductDetailsView
TO 'member'@'localhost';

GRANT SELECT
ON MuskieCo.MemberPurchaseHistoryView
TO 'member'@'localhost';

SHOW GRANTS FOR 'cashier'@'localhost';
SHOW GRANTS FOR 'member'@'localhost';

EXPLAIN
SELECT SUM(TotalPrice)
FROM `Transaction`
WHERE PurchaseDate = CURDATE();

CREATE INDEX idx_PurchaseDate
ON `Transaction` (PurchaseDate, TotalPrice);

EXPLAIN
SELECT StoreID, ProductID, QuantityInStock
FROM Merchandise
WHERE QuantityInStock < 20;

CREATE INDEX idx_QuantityInStock
ON Merchandise (QuantityInStock);
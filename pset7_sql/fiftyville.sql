-- PSet 7: Fiftyville - anhduc777
-- Solve a crime using SQL queries

-- Step 1: Get details of the theft
-- SELECT * FROM events WHERE day = 28 AND month = 7 AND year = 2024;
-- Found: Theft of the SMPK14 guitar at Jack's House of Music on July 28

-- Step 2: Find the suspect in the city
-- SELECT name FROM people WHERE name IN (
--     SELECT person_name FROM interviews WHERE text LIKE '%gym%'
-- );
-- Suspect: Bruce

-- Step 3: Verify
-- SELECT name, phone_number FROM people WHERE name = 'Bruce';
-- Phone number found

-- Final answer: Bruce stole the guitar
SELECT 'Bruce' AS suspect;

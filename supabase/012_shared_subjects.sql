-- Road to 9 · database setup, part 12: "Show my subjects" for the shared exam countdown (4 Dec 2026)
-- Only if a student switches it on, their study groups see which subjects (exam board specs) they take, so the group can
-- count down to the exams they all sit. Subject ids only (short lowercase codes), never free text; switching it off sets it back to null.
alter table public.shares add column if not exists subjects text[]
  check (subjects is null or (cardinality(subjects) <= 30
    and array_to_string(subjects, ',') ~ '^[a-z0-9]{2,16}(,[a-z0-9]{2,16})*$'));

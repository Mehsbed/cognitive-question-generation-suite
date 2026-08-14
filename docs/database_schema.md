# Relational Database Schema Design

This document details the relational database schema supporting the student scholarship portal, user management system, examination module, proctoring configuration, and audit tracking.

---

## 🔑 Key Relationship Flow

```
USER
 ├── ADMIN / CSR (Support Roles)
 └── STUDENT
      ├── SCHOLARSHIP APPLICATION
      ├── EXAM ATTEMPT & RESULTS
      └── COURSE & DOCUMENTATION
```

---

## 📂 Table Definitions

### Module: User Management & Authentication

#### 1. `users_master`
Stores primary authentication and account status metadata for all system actors.

| Column Name | Data Type | Key / Constraint | Description / ENUM Values |
| :--- | :--- | :--- | :--- |
| `user_id` | `BIGINT` | Primary Key | Unique user identifier |
| `username` | `VARCHAR(100)` | Unique | Login user handle |
| `email` | `VARCHAR(150)` | Unique | Email address |
| `mobile` | `VARCHAR(15)` | - | Mobile contact number |
| `password_hash` | `VARCHAR(255)` | - | Encrypted credential |
| `user_type` | `ENUM` | - | `'ADMIN'`, `'CSR'`, `'STUDENT'`, `'PARENT'` |
| `status` | `ENUM` | - | `'ACTIVE'`, `'BLOCKED'`, `'PENDING'` |
| `last_login` | `DATETIME` | - | Most recent access timestamp |
| `created_at` | `DATETIME` | - | Record creation timestamp |
| `updated_at` | `DATETIME` | - | Record revision timestamp |

#### 2. `role_master`
Stores global roles available in the system.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `role_id` | `INT` | Primary Key | Unique role identifier |
| `role_code` | `VARCHAR(50)` | Unique | System identifier (e.g. `'ROLE_ADMIN'`) |
| `role_name` | `VARCHAR(100)` | - | Human readable name |

#### 3. `user_role`
Mapping table associating users to specific system roles.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `user_role_id` | `VARCHAR(50)` | Primary Key | Mapping identifier |
| `user_id` | `BIGINT` | Foreign Key (`users_master`) | Associated user identifier |
| `role_id` | `INT` | Foreign Key (`role_master`) | Associated role identifier |

---

### Module: Student Profile & Enrollment

#### 4. `student_master`
Stores student personal details, Aadhaar number, income bracket, and category.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `student_id` | `BIGINT` | Primary Key | Unique student identifier |
| `user_id` | `BIGINT` | Foreign Key (`users_master`) | Links to core user credentials |
| `first_name` | `VARCHAR(100)` | - | First name |
| `last_name` | `VARCHAR(100)` | - | Last name |
| `dob` | `DATE` | - | Date of birth |
| `gender` | `ENUM` | - | `'M'` (Male), `'F'` (Female), `'O'` (Other) |
| `upload_photo` | `VARCHAR(255)` | - | Link to profile picture asset |
| `aadhaar_no` | `VARCHAR(20)` | Unique | Aadhaar national ID |
| `category` | `ENUM` | - | `'GEN'`, `'OBC'`, `'SC'`, `'ST'` |
| `annual_income` | `DECIMAL(12,2)` | - | Household annual earnings |
| `education_level`| `VARCHAR(100)` | - | Current educational level |

#### 5. `student_addresses`
Stores primary residential addresses of students.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `address_id` | `INT` | Primary Key | Address identifier |
| `student_id` | `VARCHAR(50)` | Foreign Key (`student_master`)| Student mapping |
| `address` | `VARCHAR(255)` | - | Complete address string |
| `state` | `VARCHAR(100)` | - | State |
| `city` | `VARCHAR(100)` | - | City |
| `pincode` | `INT` | - | Postal PIN Code |

#### 6. `student_education_details`
Defines sequential educational level milestones.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `education_level_id`| `INT` | Primary Key | Education level milestones identifier |
| `level_code` | `VARCHAR(20)` | Unique | Milestone identifier (e.g. `'SSC'`, `'HSC'`) |
| `level_name` | `VARCHAR(100)` | - | Description (e.g., `'Secondary School'`) |
| `sequence_no` | `INT` | - | Chronological level sequence |

#### 7. `courses_master`
Listing of educational programs and courses.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `course_id` | `BIGINT` | Primary Key | Course identifier |
| `course_code` | `VARCHAR(50)` | Unique | Course code |
| `course_name` | `VARCHAR(200)` | - | Complete course title |
| `education_level_id`| `INT` | Foreign Key | Associated milestone |
| `duration_years` | `INT` | - | Years required to complete |
| `is_professional` | `TINYINT` | - | flag indicating if professional program ($0$ or $1$) |

#### 8. `institutes_master`
Approved academic institutions (schools, colleges, universities).

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `institute_id` | `BIGINT` | Primary Key | Institution identifier |
| `institute_name` | `VARCHAR(200)` | - | School/University name |
| `institute_type` | `ENUM` | - | `'SCHOOL'`, `'COLLEGE'`, `'UNIVERSITY'` |
| `board_university` | `VARCHAR(200)` | - | Governing board or university |
| `state` | `VARCHAR(100)` | - | State |
| `city` | `VARCHAR(100)` | - | City |

#### 9. `academic_year_master`
Active scholastic years.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `academic_year_id` | `INT` | Primary Key | Academic year identifier |
| `year_label` | `INT` | - | Year indicator (e.g., `2026`) |
| `start_date` | `DATE` | - | Academic year start |
| `end_date` | `DATE` | - | Academic year end |

#### 10. `student_course_details`
Historical list mapping students to institutes, courses, and current years.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `student_course_id`| `BIGINT` | Primary Key | Mapping identifier |
| `student_id` | `BIGINT` | Foreign Key (`student_master`)| Student |
| `institute_id` | `BIGINT` | Foreign Key (`institutes_master`)| Institute |
| `course_id` | `BIGINT` | Foreign Key (`courses_master`)| Course |
| `academic_year_id` | `INT` | Foreign Key (`academic_year_master`)| Academic year |
| `admission_year` | `YEAR` | - | Year of entry |
| `current_year` | `INT` | - | Current year of study |
| `semester` | `INT` | - | Current semester |
| `roll_no` | `VARCHAR(50)` | - | Roll number |
| `enrollment_no` | `VARCHAR(50)` | - | Enrollment registration code |
| `study_mode` | `ENUM` | - | `'REGULAR'`, `'DISTANCE'`, `'ONLINE'` |
| `course_status` | `ENUM` | - | `'ONGOING'`, `'COMPLETED'`, `'DROPPED'` |
| `is_current` | `TINYINT` | - | Is this the active enrollment ($1$) |
| `created_at` | `DATETIME` | - | Timestamp |

#### 11. `student_documents`
Stores supporting verification document references uploaded by students.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `doc_id` | `INT` | Primary Key | Document identifier |
| `student_id` | `VARCHAR(50)` | Foreign Key (`student_master`)| Student mapping |
| `doc_type` | `VARCHAR(100)` | - | Document class (e.g., `'IncomeCertificate'`) |
| `file_path` | `VARCHAR(255)` | - | Storage path/URI |
| `verification_status`| `VARCHAR(50)` | - | e.g. `'PENDING'`, `'VERIFIED'`, `'REJECTED'` |
| `timestamp` | `DATETIME` | - | Upload timestamp |

---

### Module: Scholarship Applications

#### 12. `scholarship_applications`
Tracks scholarship filings and approval allocations.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `application_id` | `BIGINT` | Primary Key | Application identifier |
| `student_id` | `BIGINT` | Foreign Key (`student_master`)| Student mapping |
| `scholarship_id` | `BIGINT` | - | Associated scholarship program |
| `application_status`| `ENUM` | - | `'SUBMITTED'`, `'UNDER_REVIEW'`, `'APPROVED'`, `'REJECTED'` |
| `applied_on` | `DATETIME` | - | Submission date |
| `approved_on` | `DATETIME` | - | Decision date |
| `approved_amount` | `DECIMAL(12,2)` | - | Funded amount |

---

### Module: Examination & Question Bank

#### 13. `exam_master`
Stores examination configurations linked to syllabus topics.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `exam_id` | `VARCHAR(50)` | Primary Key | Exam identifier |
| `scholarship_id` | `VARCHAR(50)` | - | Target scholarship program |
| `exam_name` | `VARCHAR(200)` | - | Name of test |
| `exam_duration` | `TIME` | - | Allowed testing duration |
| `exam_marks` | `FLOAT` | - | Max total score |
| `exam_status` | `INT` | - | e.g. Active ($1$), Archived ($0$) |
| `stream_name` | `VARCHAR(100)` | - | e.g. `'Science'`, `'Commerce'` |
| `exam_level` | `VARCHAR(50)` | - | Difficulty band target |
| `student_class_grade`| `VARCHAR(50)` | - | Target class level (e.g. `'Class 11'`) |
| `syllabus_name` | `VARCHAR(200)` | - | Board syllabus (e.g. `'CBSE'`) |
| `syllabus_topic_name`| `VARCHAR(200)` | - | Subject Topic |
| `syllabus_sub_topic_name`| `VARCHAR(200)` | - | Subject Subtopic |

#### 14. `question_bank`
Stores test questions mapped by estimated difficulty.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `question_id` | `VARCHAR(50)` | Primary Key | Question identifier |
| `exam_id` | `VARCHAR(50)` | Foreign Key (`exam_master`)| Associated exam layout |
| `question_text` | `VARCHAR(2000)`| - | Stem question text |
| `difficulty` | `VARCHAR(50)` | - | Calibrated label (`'Easy'`, `'Medium'`, `'Hard'`) |
| `question_reference`| `VARCHAR(255)` | - | Source details / context |
| `timestamp` | `DATETIME` | - | Creation date |

#### 15. `question_options`
Options for multiple-choice questions.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `option_id` | `INT` | Primary Key | Option identifier |
| `question_id` | `VARCHAR(50)` | Foreign Key (`question_bank`)| Associated question |
| `option_text` | `VARCHAR(1000)`| - | Distractor or correct option text |
| `correct_option` | `VARCHAR(10)` | - | Indicates option index (e.g. `'A'`) if correct |

#### 16. `student_exam_attempts`
Tracks individual student exam attempts.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `attempt_id` | `VARCHAR(50)` | Primary Key | Attempt identifier |
| `student_id` | `VARCHAR(50)` | Foreign Key (`student_master`)| Student |
| `exam_id` | `VARCHAR(50)` | Foreign Key (`exam_master`)| Exam |
| `is_correct` | `VARCHAR(500)` | - | JSON log tracking correctness per question |
| `start_time` | `DATETIME` | - | Access start |
| `end_time` | `DATETIME` | - | Submission end |
| `score` | `INT` | - | Final raw marks score |

#### 17. `exam_results`
Calculated statistics for finished exams.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `result_id` | `INT` | Primary Key | Result record identifier |
| `attempt_id` | `VARCHAR(50)` | Foreign Key (`student_exam_attempts`)| Reference to raw attempt |
| `stud_id` | `VARCHAR(50)` | - | De-normalized student mapping |
| `percentage` | `FLOAT` | - | Final percent score |
| `result_status` | `VARCHAR(50)` | - | e.g. `'PASS'`, `'FAIL'` |

---

### Module: Proctoring & Compatibility Rules

#### 18. `system_compatibility_master`
Controls technical proctoring thresholds, pop-up locks, and OS checks required to launch the exam.

| Column Name | Data Type | Key / Constraint | Description / ENUM Values |
| :--- | :--- | :--- | :--- |
| `compatibility_id` | `INT` | Primary Key | Rule identifier |
| `module_name` | `ENUM` | - | `'EXAM'`, `'PAYMENT'`, `'UPLOAD'`, `'PORTAL'` |
| `platform_type` | `ENUM` | - | `'WEB'`, `'MOBILE'`, `'DESKTOP'` |
| `os_type` | `ENUM` | - | `'WINDOWS'`, `'MAC'`, `'LINUX'`, `'ANDROID'`, `'IOS'` |
| `min_os_version` | `VARCHAR(20)` | - | Minimum supported version |
| `browser_name` | `ENUM` | - | `'CHROME'`, `'FIREFOX'`, `'EDGE'`, `'SAFARI'`, `'APP'` |
| `min_browser_version`| `VARCHAR(20)` | - | Minimum browser version |
| `device_type` | `ENUM` | - | `'DESKTOP'`, `'LAPTOP'`, `'TABLET'`, `'MOBILE'` |
| `min_screen_width` | `INT` | - | Minimum resolution width (pixels) |
| `min_screen_height` | `INT` | - | Minimum resolution height (pixels) |
| `min_internet_speed_mbps`| `INT` | - | Minimum bandwidth |
| `webcam_required` | `TINYINT` | - | Proctoring requirement ($1$) |
| `mic_required` | `TINYINT` | - | Proctoring requirement ($1$) |
| `javascript_required`| `TINYINT` | - | Require client-side JS ($1$) |
| `popup_allowed` | `TINYINT` | - | Require pop-up blocker disable ($1$) |
| `rule_type` | `ENUM` | - | `'BLOCK'`, `'WARN'`, `'ALLOW'` |
| `message_to_user` | `VARCHAR(255)` | - | Banner message displayed to ineligible systems |
| `priority_order` | `INT` | - | Evaluation priority ordering |

---

### Module: Global Audit Tracking

#### 19. `audit`
Global fields appended to core tables for transactional change auditing.

| Column Name | Data Type | Key / Constraint | Description |
| :--- | :--- | :--- | :--- |
| `is_active` | `TINYINT` | - | Logical soft-deletion flag ($0$ or $1$) |
| `created_at` | `DATETIME` | - | Creation date |
| `updated_at` | `DATETIME` | - | Modification date |

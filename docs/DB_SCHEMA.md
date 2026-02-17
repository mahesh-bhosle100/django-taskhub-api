

This project uses a normalized relational schema for tasks with reusable categories and tags.



erDiagram
    USERS_CUSTOMUSER ||--o{ TODO_TASK : owns
    USERS_CUSTOMUSER ||--o{ TODO_TASK : last_modified_by
    TODO_CATEGORY ||--o{ TODO_TASK : categorizes
    TODO_TASK ||--o{ TODO_TASK_TAGS : has
    TODO_TAG ||--o{ TODO_TASK_TAGS : labels

    USERS_CUSTOMUSER {
        bigint id PK
        varchar username
        varchar email
        varchar phone
        varchar role
        boolean email_verified
    }

    TODO_CATEGORY {
        bigint id PK
        varchar name UK
    }

    TODO_TAG {
        bigint id PK
        varchar name UK
    }

    TODO_TASK {
        bigint id PK
        bigint user_id FK
        bigint category_id FK
        bigint last_modified_by_id FK
        varchar title
        text description
        boolean completed
        varchar priority
        datetime due_date
        datetime created_at
        datetime updated_at
        boolean is_deleted
        datetime deleted_at
    }

    TODO_TASK_TAGS {
        bigint id PK
        bigint task_id FK
        bigint tag_id FK
    }
```

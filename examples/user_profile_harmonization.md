# Data Harmonization Example: User Profiles

This example demonstrates how the Data Harmonization Agent processes a source CSV with combined fields and different naming conventions to match a target destination schema.

## 1. Input Data

### Source Sample (CSV)
```csv
id,full_name,joined_on
1,John Doe,2023-01-01
2,Jane Marie Smith,2023-01-05
3,Alex Jones,2022-11-20
```

### Destination Schema (CSV)
```csv
user_id,first_name,last_name,signup_date
```

---

## 2. Agent Response

### Analysis and Mapping
The agent identifies semantic relationships between the columns:
*   `id` → `user_id` (Rename)
*   `full_name` → `first_name` & `last_name` (Split)
*   `joined_on` → `signup_date` (Rename)

### Suggested Transformations
1.  **Renaming:** Change column headers to match the destination schema.
2.  **Splitting Logic:** Split the `full_name` string at the first space. The first part is assigned to `first_name`, and the remainder to `last_name`. This handles middle names by including them in the `last_name` field.
3.  **Date Formatting:** Ensure the date remains in `YYYY-MM-DD` format.

### Python Implementation (Pandas)

```python
import pandas as pd
import io

# --- 1. Load Source Data ---
source_csv = """id,full_name,joined_on
1,John Doe,2023-01-01
2,Jane Marie Smith,2023-01-05
3,Alex Jones,2022-11-20
"""
df_source = pd.read_csv(io.StringIO(source_csv))

# --- 2. Implement Transformations ---

# Step 2a: Rename direct mapping columns
df_harmonized = df_source.rename(columns={
    'id': 'user_id',
    'joined_on': 'signup_date'
})

# Step 2b: Split 'full_name' into 'first_name' and 'last_name'
# n=1 ensures we split only on the first space, keeping multi-part names together.
df_harmonized[['first_name', 'last_name']] = (
    df_harmonized['full_name']
    .str.split(' ', n=1, expand=True)
)

# Step 2c: Drop the original 'full_name' column
df_harmonized = df_harmonized.drop(columns=['full_name'])

# Step 2d: Reorder columns to match the destination schema exactly
df_destination = df_harmonized[['user_id', 'first_name', 'last_name', 'signup_date']]

# --- 3. Output ---
print(df_destination)
```

**Harmonized Result:**
| user_id | first_name | last_name | signup_date |
| :--- | :--- | :--- | :--- |
| 1 | John | Doe | 2023-01-01 |
| 2 | Jane | Marie Smith | 2023-01-05 |
| 3 | Alex | Jones | 2022-11-20 |

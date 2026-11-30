SELECT
    le.employee_name AS employee,
    re.employee_name AS manager
FROM df_employees AS le
LEFT JOIN df_employees AS re
ON le.manager_id = re.employee_id

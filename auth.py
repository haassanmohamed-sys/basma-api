from db import cursor


def login(emp_no, password):

    sql = """
    SELECT e.emp_no,
           e.emp_name
    FROM payroll.emp e,
         payroll.emp_login l
    WHERE e.emp_no = l.emp_no
      AND e.emp_no = :emp
      AND l.password = :pwd
      AND l.is_active = 1
    """

    cursor.execute(
        sql,
        {
            "emp": emp_no,
            "pwd": password
        }
    )

    row = cursor.fetchone()

    if row:
        return {
            "success": True,
            "emp_no": row[0],
            "emp_name": row[1]
        }

    return {
        "success": False
    }
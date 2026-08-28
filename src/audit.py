import pandas as pd
users = pd.read_csv("data/users.csv")
roles = pd.read_csv("data/roles.csv")
user_roles = pd.read_csv("data/user_roles.csv")
DORMANT_THRESHOLD_DAYS = 90
MAX_ALLOWED_ROLES = 5
PAYROLL_CREATE_ROLE = "R002"
PAYROLL_APPROVE_ROLE = "R003"

def orphanaccounts():
    orphan_accounts=pd.merge(users[users["status"]=="terminated"],user_roles, on="user_id")
    return(orphan_accounts[["user_id","username","status","role_id"]])
def lastlogin():
    users["last_login"] = pd.to_datetime(users["last_login"])
    today = pd.Timestamp.now()
    users["difference"] = (today -users["last_login"]).dt.days
    return (users[users["difference"] > DORMANT_THRESHOLD_DAYS][["user_id", "difference"]])

def sodcontrol():
    payroll_create_user = user_roles[user_roles["role_id"] == PAYROLL_CREATE_ROLE]["user_id"]
    payroll_approve_user = user_roles[user_roles["role_id"] == PAYROLL_APPROVE_ROLE]["user_id"]
    sod_check = payroll_create_user[payroll_create_user.isin(payroll_approve_user)]
    return sod_check

def rolecount():
    role_count = user_roles.groupby("user_id").size()
    return(role_count[role_count >MAX_ALLOWED_ROLES])
if __name__ == "__main__":
    sonuc1=orphanaccounts()
    sonuc1["risk_type"] = "Orphaned Account"
    
    sonuc2=lastlogin()
    sonuc2["risk_type"] = "Dormant Access"

    sonuc3=sodcontrol()
    sonuc3 = sonuc3.to_frame(name = "user_id")
    sonuc3["risk_type"] = "SoD Violation"

    sonuc4=rolecount()
    sonuc4 = sonuc4.to_frame(name="role_count")
    sonuc4 = sonuc4.reset_index()
    sonuc4["risk_type"] = "Excessive Privilege"

    final_result = pd.concat([sonuc1,sonuc2,sonuc3,sonuc4])
    final_result = final_result.reset_index(drop=True)
    final_result.to_csv("output/risk_report.csv",index=False)







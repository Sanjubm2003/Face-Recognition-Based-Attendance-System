import requests

def saveStudent(student_name):

    url="http://localhost/my_project/save_student.php"
    param={"names":student_name}
    
    resp=requests.get(url,param)
    print(resp)

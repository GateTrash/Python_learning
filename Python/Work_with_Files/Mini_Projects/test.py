
with open("/Users/a0000/Developer/Git_Repositories/Python_learning/Python/Work_with_Files/Notes/ashole.txt", "r", encoding="utf-8") as file:
        content = file.read()
        unique_number = content[0:content.find("\n")]
        text_point = content.find("/txt") 
        title_point = content.find("/tl")
        date_point = content.find("/dt")
        title = content[title_point+4:text_point]
        text = content[text_point+4:date_point]
        date = content[date_point+3:]
        
        print(f"unique number: {unique_number}")
        print(f"title: {title}")
        print(f"text: {text}")
        print(f"date: {date}")
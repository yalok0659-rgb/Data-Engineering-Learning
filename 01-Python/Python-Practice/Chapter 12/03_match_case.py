# def http_status(status):
#     match status:
#         case 200:
#             return "Ok"
#         case 404:
#             return "Not Found"
#         case 500:
#             return "Internal Server Error"
#         case _:
#             return "unknown status"

# print(http_status(200))
# print(http_status(404))
# print(http_status(500))
# print(http_status(600))

def weeks(week):
    match week:
        case "Monday":
            return "1st day of office"
        case "Tuesday":
            return "2nd day of office"
        case "Wednesday":
            return "3rd day of office"
        case "Thursday":
            return "4th day of office"
        case "Friday":
            return "5th day of office"
        case "Saturday":
            return "Holiday of office"
        case "Sunday":
            return "Enjoy your day.It's holiday"
        case _:
            return "no match"
        
print(weeks("Monday"))
print(weeks("Sunday"))
print(weeks("Friday"))

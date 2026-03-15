#list --> data structure which can hold multiple values of multiple type
#array --> data structure which can hold multiple values of same type
list_of_cloud = ["aws","azure","gcp","digital ocean","utho","alibaba","oracle"]
cloud = "gcp" # variable
print(list_of_cloud)

# add a new cloud salesforce
list_of_cloud.append("Salesfore")

# add a new cloud IBM
list_of_cloud.append("IBM") # adds to the ends of list

print(list_of_cloud)

list_of_cloud.insert(2,"heroku")
print(list_of_cloud)

#insert "Hello cloud" to 0th index
list_of_cloud.insert(0,"HELLO CLOUD")
print(list_of_cloud)

print(len(list_of_cloud))
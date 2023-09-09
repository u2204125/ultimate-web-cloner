from selenium import webdriver
from selenium.webdriver.common.by import By
import os, sys, urllib

def browse_url():
	driver = webdriver.Chrome()
	driver.get("https://ifingerstudio.com/eduvalt/dashboard/")

	return driver

def action(driver):
	commands = [
		"Save only html",
		"Save only css",
		"Save only js",
		"Save only images",
		"Save all",
		"Exit"
	]
	for index, cmd in enumerate(commands):
		print(f"{index+1}| {cmd}")

	inp = int(input("Enter your choice: "))
	if(inp==1):
		fetch(driver, targets="html")
	elif(inp==2):
		fetch(driver, targets="css")
	elif(inp==3):
		fetch(driver, targets="js")
	elif(inp==4):
		fetch(driver, targets="img")
	elif(inp==5):
		fetch(driver, targets="html,css,js,img")
	elif(inp==6):
		driver.close()
		sys.exit()

def ask():
	return input("Project name: ")

def fetch(driver, targets):
	os.system("cls")

	constrains = {
		"css": [{"tag": "link", "attr": "href"}],
		"js": [{"tag": "script", "attr": "src"}],
		"img": {
			0: [{"tag": "img", "attr": "src"}, {"tag": "link", "attr": "href"}],
			"exts": ["jpg", "png", "svg", "ico"]
		},
	}

	# asking the project name from the user
	project_name = ask()
	try:
		path = f"./clones/{project_name}"
		os.makedirs(path)
	except Exception as e:
		print(f"\t{e}")

	# saving all the targeted files
	for t in targets.split(','):
		if(t!=''):
			links = []

			# creating necessery directories
			if(t!="html"):
				try:
					static_path = f"{path}/{t}"
					os.makedirs(static_path)
				except Exception as e:
					print(f"\t{e}")


			if(t=="html"):
				print("\t=> Saving the html file....")
				html = open(f"{path}/{project_name}.html", 'w')
				html.write(driver.page_source)
				html.close()
			elif(t=="css" or t=="js"):
				print(f"\n\t=> Saving the {t} files....")

				# fetching the links of the static files
				for x in constrains[t]:
					for y in driver.find_elements(By.TAG_NAME, x["tag"]):
						if(y.get_attribute(x["attr"]).find(f".{t}") != -1):
							links.append(y.get_attribute(x["attr"]))
			elif(t=="img"):
				print("\t=> Saving the images....")

				# fetching the links of the images
				for x in constrains[t][0]:
					for y in driver.find_elements(By.TAG_NAME, x["tag"]):
						ext_found = False
						for z in constrains[t]["exts"]:
							if(y.get_attribute(x["attr"]).find(f".{z}") != -1):
								ext_found = True
								break
						
						if(ext_found):
							links.append(y.get_attribute(x["attr"]))


			# storing the fetched files
			saved_files = 0
			for link in set(links):
				# !!!needs a user-custom link formetter here!!!

				file_path = f"{static_path}/{os.path.basename(link.split('?')[0])}"
				print(f"\t\t-> Storing \"{file_path}\" ")
				
				try:
					urllib.request.urlretrieve(link, file_path)
					saved_files += 1
				except Exception as e:
					print(f"\t{e}")

			
			if(t!="html"):
				print(f"\n\tTotal ({saved_files}) files has been saved!!")


	action(driver)
import actions

def main():
	driver = actions.browse_url()
	actions.action(driver)

if __name__ == '__main__':
	main()
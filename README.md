# Zendesk_search 

A simple command line application to search the data and return the results in a human readable format.

Using pandas to handle input files. Dataframe merged by organization_id.

Cancel function added to help users to skip searching and to return to the welcome page.

## Input:

organizations.json, tickets.json, users.json

Input file is located at `/src/main/python/properties/` 

## Output:

Output to console as Zendesk Coding Challenge.pdf described.

## Installing

Install pandas

```
sudo -H pip3 install pandas
```

Install from source codes.

```
python3 setup.py sdist
```

Untar the tarball under dist folder, the tarball name is `zendesk_search-1.0.tar.gz`

## Running the tests

Make sure pytest has been installed. Otherwise, install pytest before started.

````
sudo apt install python3-pytest
````

Go to test folder, run 

```
sudo pytest-3 test.py
```

## Running the project

After installing or starting with tarball, cd `~/zendesk_search-1.0/src/main/python/`, run

```
python3 zendesk_search.py -o <organization_file_path> -u <user_file_path> -t <ticket_file_path>
```
Or using the default arguments, only run 

```
python3 zendesk_search.py
```

Results will show in the console
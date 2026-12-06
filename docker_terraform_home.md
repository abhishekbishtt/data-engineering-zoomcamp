1) 
  
  docker run --rm -it python:3.13.11-slim python  
  #by this command the docker will download and run the given python but you cannot run the terminal command here as it can only execute python
  #--rm closes the docker container automatically and free up the space -it makes it posssible to interact via terminal 

  docker run --rm --entrypoint bash -it python:3.13.11-slim python 
  #entrypoint bash helps us to start container and run things via bash
    
2)
- db is the Docker Compose service name, used for communication between containers in the given code 
- 5432 is PostgreSQL's internal container port.
- 5433 is the port exposed on your host machine (localhost).
So:
- From another Docker container: db:5432
- From your host machine: localhost:5433

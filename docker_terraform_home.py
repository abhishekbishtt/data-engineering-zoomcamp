1) 
  
  docker run --rm -it python:3.13.11-slim python  
  #by this command the docker will download and run the given python but you cannot run the terminal command here as it can only execute python
  #--rm closes the docker container automatically and free up the space -it makes it posssible to interact via terminal 

  docker run --rm --entrypoint bash -it python:3.13.11-slim python 
  #entrypoint bash helps us to start container and run things via bash
    

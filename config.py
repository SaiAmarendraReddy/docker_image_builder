from python_on_whales import DockerClient

class Config:
    docker_client = DockerClient()
    __compose_env_files = list()

    '''compose env files'''
    @property
    def COMPOSE_ENV_FILES(self):
        return self.__compose_env_files
    
    @COMPOSE_ENV_FILES.setter
    def COMPOSE_ENV_FILES(self,compose_env_file):
        self.__compose_env_files.extend(compose_env_file)
    
    '''github token property (github access token)'''
    @property
    def GITHUB_TOKEN(self):
        return self._github_token

    @GITHUB_TOKEN.setter
    def GITHUB_TOKEN(self,token):
        self._github_token = token

    '''Repository name property (e.g., 'username/project')'''
    @property
    def FULL_REPO_NAME(self):
        return self._full_repo_name
    
    @FULL_REPO_NAME.setter
    def FULL_REPO_NAME(self, full_repo_name):
        self._full_repo_name = full_repo_name
        [user_name, repo_name] = full_repo_name.split("/")
        self.USER_NAME = user_name
        self._repo_name = repo_name
        self._local_path = "./repo/"+repo_name

    '''Clone repo path property (Local directory for the source code)'''
    @property
    def CLONE_REPO_PATH(self):
        return self._local_path
    
    @CLONE_REPO_PATH.setter
    def CLONE_REPO_PATH(self, local_path):
        self._local_path = local_path

    '''Branch property (he specific branch to monitor)'''
    @property
    def BRANCH(self):
        return self._branch
    
    @BRANCH.setter
    def BRANCH(self, branch):
        self._branch = branch

    '''Image name property (Name for the fallback Docker image)'''
    @property
    def IMAGE_NAME(self):
        return self._image_name
    
    @IMAGE_NAME.setter
    def IMAGE_NAME(self, image_name):
        self._image_name = image_name

    '''check interval property (Seconds between checks)'''
    @property
    def CHECK_INTERVAL(self):
        return self._check_interval
    
    @CHECK_INTERVAL.setter
    def CHECK_INTERVAL(self, check_interval = 60):
        self._check_interval = check_interval

    '''User name property'''
    @property
    def USER_NAME(self):
        return self._user_name
    
    @USER_NAME.setter
    def USER_NAME(self, user_name):
        self._user_name = user_name
    
    '''repo name property'''
    @property
    def REPO_NAME(self):
        return self._repo_name
    
    @REPO_NAME.setter
    def REPO_NAME(self, repo_name):
        self._repo_name = repo_name

    
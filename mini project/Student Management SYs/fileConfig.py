import json, os
class FileConfig:

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    Resultfilepath = os.path.join(
            BASE_DIR,
            "Data",
            "studentResult.json"
        )

    StudentFilePath = os.path.join(
        BASE_DIR,
        "Data",
        "studentData.json"
    )

    @staticmethod
    def Result_load_data():
        if os.path.exists(FileConfig.Resultfilepath):
            try:
                with open(FileConfig.Resultfilepath, "r") as file:
                    return json.load(file)

            except json.JSONDecodeError:
                return {}

        else:
            return {}

    @staticmethod
    def Result_save_data(data):
        if os.path.exists(FileConfig.Resultfilepath):
            try:
                with open(FileConfig.Resultfilepath, "w") as file:
                    json.dump(data, file, indent=4)

            except json.JSONDecodeError:
                print("Error occures in save_data")
        else:
            print("File not found..! resultData.json") 

    @staticmethod
    def Student_load_data():
        if os.path.exists(FileConfig.StudentFilePath):
            try:
                with open(FileConfig.StudentFilePath, "r") as file:
                    return json.load(file)
            except json.JSONDecodeError:
                print("Error in Student_load_data...!")
                return {}
        else:
            print("file not found...! studentData.json")
            return {}

    @staticmethod
    def Student_save_Data(data):
        if os.path.exists(FileConfig.StudentFilePath):
            try:
                with open(FileConfig.StudentFilePath, "w") as file:
                    json.dump(data, file, indent= 4)

            except json.JSONDecodeError:
                print("Error in Student_save_Data")
                return {}
        else:
            print("File not found..! studentData.json")
            return {}








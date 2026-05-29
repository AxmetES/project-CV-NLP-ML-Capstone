import os


class Settings:
    def __init__(self):
        self.BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.DATA_DIR = os.path.join(self.BASE_DIR, 'data')
        self.FILES_DIR = os.path.join(self.BASE_DIR, 'files')

        self.SECRET_KEY = ''
        self.DEBUG = True
        self.ALLOWED_HOSTS = ['*']

        self.SKILLS_DICT = [
            # Языки программирования
            "python", "java", "javascript", "typescript", "golang", "php",
            "ruby", "scala", "cpp", "csharp",

            # Фреймворки
            "django", "fastapi", "flask", "spring", "laravel", "symfony",
            "yii", "angular", "angularjs", "react", "reactjs", "vue", "vuejs",
            "node.js", "nodejs", "asp.net", "ruby on rails",
            "unity", "unreal engine",

            # Базы данных
            "sql", "mysql", "postgresql", "mongodb", "oracle", "redis",
            "elasticsearch", "mssql", "sqlite", "pl/sql", "foxpro",
            "nosql", "rabbitmq", "clickhouse",

            # DevOps / Инфраструктура
            "docker", "kubernetes", "ansible", "terraform", "jenkins",
            "gitlab", "github", "bitbucket", "bamboo", "vagrant",
            "nginx", "linux", "bash", "ci/cd",

            # Виртуализация
            "vmware", "esxi", "hyper-v",

            # Сети
            "cisco", "mikrotik", "tcp/ip", "dns", "dhcp", "vpn",
            "firewall", "vlan", "ospf", "bgp", "mpls", "ubiquiti",
            "asterisk", "zabbix", "wi-fi",

            # Microsoft
            "windows server", "active directory", "exchange server",
            "sharepoint", "ms office",

            # 1C и СНГ специфика
            "1с", "битрикс", "bitrix24", "мегаплан", "1с", "1c",
            "diasoft", "криптопро", "касперский", "drweb",

            # Мониторинг и инструменты
            "jira", "confluence", "git", "selenium",
            "postman", "grafana", "prometheus",

            # Методологии
            "scrum", "kanban", "agile", "tdd",

            # QA
            "тестирование", "qa", "автотестирование",

            # Железо
            "ремонт пк", "сборка пк", "оргтехника",
            "серверное оборудование", "сетевое оборудование",

            # SAP
            "sap", "erp", "crm",

            # Web дополнительно
            "jquery", "html", "css", "json", "xml",
            "bootstrap", "ajax", "grunt", "sass",
            "html dom", "w3css", "es5", "es6",
        ]
        self.SKILL_ALIASES = {
            "1c": "1с",
            "1С": "1с",
            "1с": "1c",
            "1с:предприятие": "1с",
            "1с 8": "1с",
            "ms sql": "mssql",
            "microsoft office": "ms office",
            "wi-fi": "wifi",
            "c#": "csharp",
            "c++": "cpp",
        }

        self.MODEL_PATH = os.path.join(self.BASE_DIR, "models", "salary_model.pkl")
        self.FEATURES_PATH = os.path.join(self.BASE_DIR, "models", "feature_cols.pkl")


settings = Settings()
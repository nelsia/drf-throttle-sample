import multiprocessing

wsgi_app = 'config.wsgi:application'

deamon = False

bind = '0.0.0.0:8000'

worker_class = "sync"

# 本来は(CPU数 * 2) + 1 にするが開発環境のため2に固定
workers = 2
# workers = (multiprocessing.cpu_count() * 2) + 1

max_requests = 1000

timeout = 60

accesslog = "-"
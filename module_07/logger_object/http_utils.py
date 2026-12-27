import logging
import time

import requests

logger = logging.getLogger('http_utils')

GET_TP_URL = 'https://api.ipify.org?format=json'


def get_ip_address() -> str:
    logger.debug('Start getting IP')
    start = time.time()
    try:
        ip = requests.get(GET_TP_URL).json()['ip']
    except Exception as e:
        logger.exception(e)
        raise e
    logger.debug('Done requesting ip in {:4f} seconds'.format(time.time() - start))
    logger.info('Ip address: {}'.format(ip))
    return ip

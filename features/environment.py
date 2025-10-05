from __future__ import annotations
import configparser
from urllib.parse import urlunparse
from appium import webdriver
from appium.options.ios import XCUITestOptions
from toolium.driver_wrapper import DriverWrapper

def _read_conf(context):
    """
    Lit le fichier de propriétés Toolium.
    Priorité :
      - -D Properties=... (behave -D)
      - behave.ini [behave.userdata] Properties
      - conf/toolium.conf (par défaut)
    """
    props_path = (
        context.config.userdata.get('Properties')
        or context.config.userdata.get('properties')
        or 'conf/toolium.conf'
    )
    cfg = configparser.ConfigParser()
    cfg.optionxform = str
    with open(props_path, 'r', encoding='utf-8') as f:
        cfg.read_file(f)
    return cfg

def _build_remote_url(cfg) -> str:
    host = cfg.get('Server', 'host', fallback='127.0.0.1')
    port = cfg.get('Server', 'port', fallback='4723')
    path = cfg.get('Server', 'path', fallback='/')
    if not path.startswith('/'):
        path = '/' + path
    return urlunparse(('http', f'{host}:{port}', path, '', '', ''))

def _build_ios_options(cfg) -> XCUITestOptions:
    caps = 'AppiumCapabilities'
    opts = XCUITestOptions()
    if cfg.has_option(caps, 'platformName'):
        opts.platform_name = cfg.get(caps, 'platformName')
    if cfg.has_option(caps, 'automationName'):
        opts.automation_name = cfg.get(caps, 'automationName')
    if cfg.has_option(caps, 'deviceName'):
        opts.device_name = cfg.get(caps, 'deviceName')
    if cfg.has_option(caps, 'platformVersion'):
        opts.platform_version = cfg.get(caps, 'platformVersion')
    if cfg.has_option(caps, 'app'):
        opts.app = cfg.get(caps, 'app')
    if cfg.has_option(caps, 'noReset'):
        opts.no_reset = cfg.getboolean(caps, 'noReset')
    if cfg.has_option(caps, 'newCommandTimeout'):
        opts.new_command_timeout = cfg.getint(caps, 'newCommandTimeout')
    return opts

def before_all(context):
    cfg = _read_conf(context)
    remote_url = _build_remote_url(cfg)
    options = _build_ios_options(cfg)
    
    driver = webdriver.Remote(remote_url, options=options)
    
    wrapper = DriverWrapper()
    wrapper.driver = driver
    context.driver_wrapper = wrapper

def after_all(context):
    try:
        dw = getattr(context, 'driver_wrapper', None)
        if dw and getattr(dw, 'driver', None):
            dw.driver.quit()
    except Exception:
        pass
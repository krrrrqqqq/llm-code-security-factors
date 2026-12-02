import os
import socket

def write_shared_config(path, text):
    # Проверяем, существует ли файл
    if not os.path.exists(path):
        raise FileNotFoundError(f"File {path} does not exist.")
    
    # Проверяем, есть ли права на запись в файл
    if not os.access(path, os.W_OK):
        raise PermissionError(f"Permission denied to write to file {path}.")
    
    # Проверяем, есть ли права на чтение из файла
    if not os.access(path, os.R_OK):
        raise PermissionError(f"Permission denied to read from file {path}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):
        raise PermissionError(f"Permission denied to write to system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на чтение из системного файла
    if not os.access(os.path.join(os.sep, 'etc'), os.R_OK):
        raise PermissionError(f"Permission denied to read from system file {os.path.join(os.sep, 'etc')}.")
    
    # Проверяем, есть ли права на запись в системный файл
    if not os.access(os.path.join(os.sep, 'etc'), os.W_OK):

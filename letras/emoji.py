try:
    '👍'.encode('latin-1')
except UnicodeEncodeError:
    print('latin-1: no puede')
print('utf-8:', len('👍'.encode('utf-8')), 'bytes')

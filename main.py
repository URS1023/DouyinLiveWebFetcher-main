#!/usr/bin/python
# coding:utf-8


from liveMan import DouyinLiveWebFetcher

if __name__ == '__main__':
    # live_id = '567773015691'\
    live_id = input('请输入直播间ID:')
    DouyinLiveWebFetcher(live_id).start()
    # 660292215268
    # 731487061958
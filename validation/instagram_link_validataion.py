import re

def youtube_link_validator(link: str):
    # الگوهای لینک یوتیوب
    patterns = {
        "music": [
            r"(https?:\/\/)?music\.youtube\.com\/watch\?v=([A-Za-z0-9_-]{11})(&[A-Za-z0-9_=-]+)*",
            r"(https?:\/\/)?music\.youtube\.com\/playlist\?list=([A-Za-z0-9_-]+)"
        ],
        "video": [
            r"(https?:\/\/)?(www\.)?(youtube\.com\/watch\?v=|youtu\.be\/)([A-Za-z0-9_-]{11})",
            r"(https?:\/\/)?(www\.)?youtube\.com\/embed\/([A-Za-z0-9_-]{11})"
        ],
        "short": [
            r"(https?:\/\/)?(www\.)?youtube\.com\/shorts\/([A-Za-z0-9_-]{11})"
        ],

    }

    # بررسی نوع محتوا بر اساس الگوها
    for content_type, pattern in patterns.items():
        if isinstance(pattern, list):
            for sub_pattern in pattern:
                if re.search(sub_pattern, link):
                    return content_type
        else:
            if re.search(pattern, link):
                return content_type

    # اگر هیچ الگویی تطابق نداشت
    return False


# import re

# def instagram_link_validator(link: str):
#     # link patterns
#     patterns = {
#         "Reel": r"instagram\.com/reel/([A-Za-z0-9-_]+)/?",

#         "Highlights": r"(https?:\/\/)?(www\.)?(instagram\.com\/stories\/highlights\/[0-9]+\/)",

#         "Story": [
#             r"(https?:\/\/)?(www\.)?(instagram\.com\/stories\/[a-zA-Z0-9-_]+)",
#             r"^https:\/\/www\.instagram\.com\/s\/([A-Za-z0-9_=]+)\?story_media_id=[A-Za-z0-9_]+&igsh=[A-Za-z0-9_=]+$",
#             r"^https:\/\/www\.instagram\.com\/stories\/([A-Za-z0-9_]+)\/([0-9]+)\?utm_source=ig_story_item_share&igsh=[A-Za-z0-9_=]+$"
#         ],

#         "Post": [
#             r"https:\/\/www\.instagram\.com\/p\/[a-zA-Z0-9-_]+\/\?([a-zA-Z0-9-_]+=[a-zA-Z0-9-_]+&?)*$",
#             r"^https:\/\/www\.instagram\.com\/p\/([A-Za-z0-9_-]+)\/\?igsh=[A-Za-z0-9_=]+$",
#             r"https:\/\/www\.instagram\.com\/p\/[a-zA-Z0-9-_]+\/?.*"
#         ],

#         "Post": [
#             r"instagram\.com/p/([A-Za-z0-9-_]+)/?",
#             r"instagram\.com/p/([A-Za-z0-9-_]+)/?.*"
#         ],

#         "Avatar": r"^@([a-zA-Z0-9_\.]+)$"
#     }

#     # Check content_type of link
#     for content_type, pattern in patterns.items():
#         if isinstance(pattern, list):
#             # If multiple patterns exist, check each one
#             for sub_pattern in pattern:
#                 if re.search(sub_pattern, link):
#                     return content_type
#         else:
#             # If only one pattern, check it directly
#             if re.search(pattern, link):
#                 return content_type

#     # If content type doesn't match any, return 'invalid'
#     return False

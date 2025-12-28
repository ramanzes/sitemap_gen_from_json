import json
import datetime
from xml.etree import ElementTree as ET
from xml.dom import minidom

# JSON данные из базы (скопируйте сюда весь предоставленный JSON)
json_data = """
[
{"type":"header","version":"5.2.2","comment":"Export to JSON plugin for PHPMyAdmin"},
{"type":"database","name":"ramanzes_itdid"},
{"type":"table","name":"xyz_sef","database":"ramanzes_itdid","data":
[
{"id":"1","link":"\/poll","alias":"poll"},
{"id":"2","link":"\/register","alias":"register"},
{"id":"3","link":"\/activate","alias":"activate"},
{"id":"4","link":"\/sregister","alias":"sregister"},
{"id":"5","link":"\/reset","alias":"reset"},
{"id":"6","link":"\/sreset","alias":"sreset"},
{"id":"7","link":"\/logout","alias":"logout"},
{"id":"8","link":"\/remind","alias":"remind"},
{"id":"9","link":"\/search","alias":"search"},
{"id":"10","link":"\/user\/editprofile","alias":"user\/editprofile"},
{"id":"11","link":"\/section?id=1","alias":"file_linux"},
{"id":"12","link":"\/section?id=2","alias":"tree_root"},
{"id":"13","link":"\/category?id=1","alias":"html-osnovy"},
{"id":"14","link":"\/category?id=2","alias":"html-5"},
{"id":"15","link":"\/category?id=3","alias":"css-osnovy"},
{"id":"16","link":"\/article?id=1","alias":"html-sozdanie-sajta"},
{"id":"17","link":"\/article?id=2","alias":"html-ssylki-i-izobrageniya"},
{"id":"18","link":"\/article?id=3","alias":"css-sintaksis"},
{"id":"19","link":"\/article?id=4","alias":"css-kak-zadat-stil"},
{"id":"20","link":"\/article?id=5","alias":"css-selektory"},
{"id":"21","link":"\/article?id=6","alias":"srs"},
{"id":"22","link":"\/category?id=4","alias":"privacy"},
{"id":"23","link":"\/section?id=3","alias":"btrfs"},
{"id":"24","link":"\/article?id=16","alias":"btrfs_backup_mbr"},
{"id":"25","link":"\/article?id=17","alias":"btrfs_from_backup_mbr"},
{"id":"29","link":"\/article?id=8","alias":"btrfs_from_backup_gpt_uuid"},
{"id":"27","link":"\/article?id=18","alias":"btrfs_backup_gpt"},
{"id":"28","link":"\/article?id=19","alias":"btrfs_from_backup_gpt"},
{"id":"30","link":"\/section?id=9","alias":"spravka"},
{"id":"31","link":"\/section?id=10","alias":"disk"},
{"id":"32","link":"\/article?id=9","alias":"mbr_gpt"},
{"id":"33","link":"\/article?id=10","alias":"name_dev_part_linux"},
{"id":"34","link":"\/article?id=11","alias":"zadacha_os"},
{"id":"35","link":"\/section?id=11","alias":"file_permissions"},
{"id":"36","link":"\/article?id=35","alias":"product"},
{"id":"37","link":"\/section?id=14","alias":"distrowatch"},
{"id":"38","link":"\/article?id=12","alias":"whereelse"},
{"id":"39","link":"\/section?id=18","alias":"base_po"},
{"id":"40","link":"\/section?id=27","alias":"base_instructions"},
{"id":"41","link":"\/section?id=15","alias":"dating_options"},
{"id":"42","link":"\/section?id=16","alias":"beginux"},
{"id":"43","link":"\/section?id=17","alias":"virt"},
{"id":"44","link":"\/article?id=36","alias":"spravka_linux_terminal"},
{"id":"45","link":"\/section?id=19","alias":"usergroup"},
{"id":"46","link":"\/article?id=13","alias":"did_you_need_gnu_linux"},
{"id":"47","link":"\/article?id=14","alias":"my_first_gnu_linux"},
{"id":"48","link":"\/section?id=20","alias":"freebsd"},
{"id":"49","link":"\/section?id=21","alias":"main_dif"},
{"id":"50","link":"\/section?id=22","alias":"gnulinux"},
{"id":"51","link":"\/article?id=15","alias":"select-gnulinux"},
{"id":"52","link":"\/section?id=23","alias":"filo_opensource"},
{"id":"53","link":"\/article?id=22","alias":"vpn_wireguard"},
{"id":"54","link":"\/section?id=25","alias":"server_privat_net"},
{"id":"55","link":"\/section?id=26","alias":"btrfs_backup"},
{"id":"56","link":"\/article?id=21","alias":"ssh_connect"},
{"id":"57","link":"\/article?id=20","alias":"vpn_outline"},
{"id":"58","link":"\/article?id=23","alias":"deb_install"},
{"id":"59","link":"\/article?id=24","alias":"ip_addres"},
{"id":"60","link":"\/article?id=25","alias":"shadowsocks"},
{"id":"61","link":"\/article?id=26","alias":"proc_linux"},
{"id":"62","link":"\/article?id=27","alias":"how_open_port"},
{"id":"63","link":"\/article?id=28","alias":"vpn_sshuttle"},
{"id":"64","link":"\/article?id=29","alias":"sshfs_mount"},
{"id":"65","link":"\/section?id=28","alias":"develop_instructions"},
{"id":"66","link":"\/article?id=30","alias":"django_apache2_wsgi"},
{"id":"67","link":"\/section?id=29","alias":"django"},
{"id":"68","link":"\/section?id=30","alias":"scripts"},
{"id":"69","link":"\/section?id=31","alias":"bashell"},
{"id":"70","link":"\/article?id=31","alias":"bashping"},
{"id":"71","link":"\/article?id=32","alias":"why_linux"},
{"id":"72","link":"\/article?id=33","alias":"sudo_python_bash"},
{"id":"73","link":"\/article?id=34","alias":"acquiring"},
{"id":"74","link":"\/section?id=32","alias":"gitlab"},
{"id":"75","link":"\/section?id=33","alias":"entergnulinux"},
{"id":"76","link":"\/section?id=34","alias":"begingnulinux"},
{"id":"77","link":"\/section?id=35","alias":"sysadmingnulinux"},
{"id":"78","link":"\/section?id=36","alias":"netgnulinux"},
{"id":"79","link":"\/section?id=37","alias":"moregnulinux"},
{"id":"80","link":"\/section?id=38","alias":"opensourceapplinux"},
{"id":"81","link":"\/section?id=39","alias":"com_gnulinux"},
{"id":"82","link":"\/section?id=40","alias":"base"},
{"id":"83","link":"\/section?id=41","alias":"docker"},
{"id":"84","link":"\/section?id=42","alias":"file_system"},
{"id":"85","link":"\/section?id=43","alias":"js"},
{"id":"86","link":"\/article?id=37","alias":"site_youtube_player"},
{"id":"87","link":"\/article?id=38","alias":"django_compressor"},
{"id":"88","link":"\/article?id=39","alias":"django_telegram_bot"},
{"id":"89","link":"\/article?id=40","alias":"django_redirect_param"},
{"id":"90","link":"\/article?id=41","alias":"apache2_redirect"},
{"id":"91","link":"\/section?id=44","alias":"python_script"},
{"id":"92","link":"\/article?id=42","alias":"python_titles_from_youtube"},
{"id":"93","link":"\/article?id=43","alias":"python_pars_video"},
{"id":"94","link":"\/section?id=45","alias":"fast_simple_inst"},
{"id":"95","link":"\/article?id=44","alias":"mkdir_and_dd_xsel"},
{"id":"96","link":"\/article?id=46","alias":"about_console"},
{"id":"97","link":"\/article?id=47","alias":"podman_docker_install"},
{"id":"98","link":"\/article?id=48","alias":"podman_telbot_example"},
{"id":"99","link":"\/article?id=49","alias":"free_disk_space"},
{"id":"100","link":"\/article?id=50","alias":"free_disk_space_docker"},
{"id":"101","link":"\/article?id=51","alias":"free_disk_space_btrfs"},
{"id":"102","link":"\/article?id=52","alias":"django-ckeditor"},
{"id":"103","link":"\/article?id=53","alias":"neovim_install"},
{"id":"104","link":"\/article?id=54","alias":"django_validation_fields_forms"},
{"id":"105","link":"\/section?id=46","alias":"docker-compose_example"},
{"id":"106","link":"\/article?id=55","alias":"docker-compose_example2"},
{"id":"107","link":"\/article?id=56","alias":"qemu_alpine_example"},
{"id":"108","link":"\/article?id=57","alias":"qemu_qcow2_resize"},
{"id":"109","link":"\/article?id=58","alias":"docker_compose_django_wsgi"},
{"id":"110","link":"\/article?id=59","alias":"linux_new_passwd"},
{"id":"111","link":"\/article?id=60","alias":"permissions_django_admin_actions"},
{"id":"112","link":"\/section?id=47","alias":"resheniya"},
{"id":"113","link":"\/article?id=61","alias":"efi_grub_reinstall"},
{"id":"114","link":"\/article?id=62","alias":"btrfs_snapshot_size"},
{"id":"115","link":"\/section?id=48","alias":"itsvoboda"},
{"id":"116","link":"\/article?id=63","alias":"xmpp_and_matrix"},
{"id":"117","link":"\/article?id=64","alias":"deltachat"},
{"id":"118","link":"\/section?id=49","alias":"python"},
{"id":"119","link":"\/article?id=65","alias":"python_except"},
{"id":"120","link":"\/category?id=5","alias":"successful-payment"},
{"id":"121","link":"\/section?id=50","alias":"cryptocurrency"},
{"id":"122","link":"\/section?id=51","alias":"cryptocurrency_wallets"},
{"id":"123","link":"\/section?id=52","alias":"blockchain_networks"},
{"id":"124","link":"\/article?id=66","alias":"samsung_hp_driver"},
{"id":"125","link":"\/section?id=53","alias":"elixir_1"},
{"id":"126","link":"\/article?id=67","alias":"elixir_altlinux_install"},
{"id":"127","link":"\/section?id=54","alias":"elixir_2"},
{"id":"128","link":"\/article?id=68","alias":"elixir_list"},
{"id":"129","link":"\/article?id=69","alias":"linux_bash_visudo"},
{"id":"130","link":"\/article?id=70","alias":"asdf_elixir_phoenix_update"},
{"id":"131","link":"\/section?id=55","alias":"kiberbesopastonst"},
{"id":"132","link":"\/article?id=71","alias":"auditd"},
{"id":"133","link":"\/section?id=56","alias":"networks"},
{"id":"134","link":"\/article?id=72","alias":"isc-dhcp-server"},
{"id":"135","link":"\/section?id=57","alias":"grub"},
{"id":"136","link":"\/article?id=73","alias":"find_grub"},
{"id":"137","link":"\/article?id=74","alias":"find_ip_by_mac"},
{"id":"138","link":"\/article?id=76","alias":"list_foldi"},
{"id":"139","link":"\/article?id=77","alias":"elixir_maps"},
{"id":"140","link":"\/article?id=78","alias":"elixir_tuple"},
{"id":"141","link":"\/article?id=79","alias":"elixir_string"},
{"id":"142","link":"\/article?id=80","alias":"elixir_mix_test"},
{"id":"143","link":"\/article?id=81","alias":"ssh_wdmycloud_gen1"},
{"id":"144","link":"\/article?id=75","alias":"root_mycloud"},
{"id":"145","link":"\/article?id=82","alias":"alpine_desktop"},
{"id":"146","link":"\/section?id=58","alias":"proxmox_ve_begin"},
{"id":"147","link":"\/article?id=84","alias":"xmodmap_mxlinux"},
{"id":"148","link":"\/article?id=85","alias":"xclip_xsel_copy"},
{"id":"149","link":"\/article?id=86","alias":"wget_curl"}
]
}
]
"""

# Настройки
domain = "https://itdid.ru"
output_file = "sitemap.xml"
current_date = (
    datetime.date.today().isoformat()
)  # Текущая дата для lastmod, например '2025-12-20'
default_priority = 0.7
default_changefreq = "yearly"

# Приоритет и changefreq для ключевых страниц (добавьте по необходимости)
priority_map = {
    "": 1.0,  # Главная страница
    "beginux": 0.9,
    "base_instructions": 0.8,
    # Добавьте другие, если нужно
}
changefreq_map = {
    "": "weekly",  # Главная
    # Добавьте другие
}

# Парсинг JSON
data = json.loads(json_data)

# Находим таблицу с данными
aliases = []
for item in data:
    if item.get("type") == "table" and item.get("name") == "xyz_sef":
        aliases = [row["alias"] for row in item["data"]]
        break

# Добавляем главную страницу вручную (если нет алиаса для /)
if "" not in aliases:
    aliases.insert(0, "")

# Исключаем нежелательные (например, служебные страницы вроде register, activate)
exclude_aliases = [
    "register",
    "activate",
    "sregister",
    "reset",
    "sreset",
    "logout",
    "remind",
    "search",
    "user/editprofile",
    "poll",
]  # Добавьте по необходимости

aliases = [
    alias
    for alias in aliases
    if alias not in exclude_aliases and not alias.startswith("page-")
]  # Исключаем page- если есть

# Генерация XML
urlset = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")

for alias in aliases:
    url = ET.SubElement(urlset, "url")
    loc = ET.SubElement(url, "loc")
    loc.text = f"{domain}/{alias}" if alias else domain + "/"

    lastmod = ET.SubElement(url, "lastmod")
    lastmod.text = current_date

    changefreq = ET.SubElement(url, "changefreq")
    changefreq.text = changefreq_map.get(alias, default_changefreq)

    priority = ET.SubElement(url, "priority")
    priority.text = str(priority_map.get(alias, default_priority))

# Красивый вывод XML
xml_str = minidom.parseString(ET.tostring(urlset)).toprettyxml(indent="    ")

# Сохраняем в файл
with open(output_file, "w", encoding="utf-8") as f:
    f.write(xml_str)

print(f"Sitemap сгенерирован и сохранён в {output_file}")

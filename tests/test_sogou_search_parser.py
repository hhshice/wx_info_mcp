import unittest
from unittest.mock import Mock, patch

from weixin_search_mcp.tools.weixin_search import sogou_weixin_search


NEW_SOGOU_HTML = '''<!doctype html><html><body>
<div class="flex items-center gap-yb-20"><div class="group flex flex-1 flex-col">
<a data-log='{"linkid":"title"}' href="http://mp.weixin.qq.com/s?__biz=abc&amp;mid=123">第一篇文章</a>
<a data-log='{"linkid":"summary"}' href="http://mp.weixin.qq.com/s?__biz=abc&amp;mid=123"><p>文章摘要</p></a>
<a data-log='{"linkid":"metainfo"}' href="http://mp.weixin.qq.com/s?__biz=abc&amp;mid=123"><div><span>测试公众号</span><span>2026-12-11</span></div></a>
</div><a data-log='{"linkid":"image"}' href="http://mp.weixin.qq.com/s?__biz=abc&amp;mid=123">图</a></div>
<div class="flex items-center gap-yb-20"><div class="group flex flex-1 flex-col">
<a data-log='{"linkid":"title"}' href="https://mp.weixin.qq.com/s?__biz=xyz&amp;mid=456">第二篇文章</a>
<a data-log='{"linkid":"summary"}' href="https://mp.weixin.qq.com/s?__biz=xyz&amp;mid=456"><p>另一摘要</p></a>
<a data-log='{"linkid":"metainfo"}' href="https://mp.weixin.qq.com/s?__biz=xyz&amp;mid=456"><div><span>另一公众号</span><span>2026-12-10</span></div></a>
</div></div>
</body></html>'''


class SogouSearchParserTest(unittest.TestCase):
    @patch('weixin_search_mcp.tools.weixin_search.get_real_url_from_sogou')
    @patch('weixin_search_mcp.tools.weixin_search.requests.get')
    def test_parses_current_page_and_deduplicates_card_links(self, mock_get, mock_resolve):
        response = Mock(status_code=200, url='https://www.sogou.com/iweixin?query=AI', text=NEW_SOGOU_HTML)
        mock_get.return_value = response

        results = sogou_weixin_search('AI', page=2)

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['title'], '第一篇文章')
        self.assertEqual(results[0]['publish_time'], '2026-12-11')
        self.assertEqual(results[0]['real_url'], 'https://mp.weixin.qq.com/s?__biz=abc&mid=123')
        self.assertEqual(results[0]['link'], results[0]['real_url'])
        self.assertEqual(results[0]['page'], '2')
        self.assertEqual(results[1]['title'], '第二篇文章')
        mock_resolve.assert_not_called()


if __name__ == '__main__':
    unittest.main()

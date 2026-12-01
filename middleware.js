// Vercel Routing Middleware: send visitors in South Korea to the Korean site on their first visit.
// A visitor who picks a language in the header switcher gets a `lang` cookie, and from then on
// that choice wins over location. Only the English page paths are matched.
export const config = {
  matcher: ['/', '/approach', '/services', '/about', '/ceo-message', '/contact'],
};

export default function middleware(request) {
  const cookie = request.headers.get('cookie') || '';
  if (/(?:^|;\s*)lang=/.test(cookie)) return;
  if (request.headers.get('x-vercel-ip-country') !== 'KR') return;
  const url = new URL(request.url);
  url.pathname = url.pathname === '/' ? '/ko' : '/ko' + url.pathname;
  return Response.redirect(url, 307);
}

<?php
/*
 * Audit page tracker (meetkhunt.com/audit/<slug>/).
 *
 * POST  JSON {slug, event, sid, vid, data}  -> appends one line to a log kept
 *       OUTSIDE public_html, and emails Meet on the events that matter.
 * GET   ?key=<read key>&since=<line>         -> returns log lines as JSON.
 *       Only the SHA-256 of the read key is stored here.
 */
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

const READ_KEY_SHA256 = 'cb1dd14292a31e61c9913fd251843ed62df6f2c0aec9f678c76f1c8b5ff796de';
const ALERT_TO = 'meet@sketfuture.com';
const EVENTS = ['view', 'unlock', 'wrong_password', 'scroll', 'section', 'time', 'click', 'leave'];
const ALERT_EVENTS = ['unlock', 'click'];

$dir = dirname(__DIR__, 2) . '/audit-tracking';
if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
$log = $dir . '/events.jsonl';

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
  header('Content-Type: application/json');
  $key = $_GET['key'] ?? '';
  if (!is_string($key) || !hash_equals(READ_KEY_SHA256, hash('sha256', $key))) {
    http_response_code(404); echo '{}'; exit;
  }
  /* One-time setup, key-protected: where to push instant alerts (kept out of the repo). */
  if (isset($_GET['set_ntfy'])) {
    $topic = preg_replace('/[^A-Za-z0-9_-]/', '', (string)$_GET['set_ntfy']);
    file_put_contents($dir . '/config.json', json_encode(['ntfy' => $topic]));
    echo json_encode(['ok' => true]); exit;
  }
  $since = max(0, (int)($_GET['since'] ?? 0));
  $lines = is_file($log) ? file($log, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) : [];
  echo json_encode(['total' => count($lines), 'events' => array_map('json_decode', array_slice($lines, $since))]);
  exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit; }

$raw = file_get_contents('php://input', false, null, 0, 4096);
$in = json_decode($raw ?: '', true);
if (!is_array($in)) { http_response_code(400); exit; }

$slug  = (string)($in['slug'] ?? '');
$event = (string)($in['event'] ?? '');
if (!preg_match('/^[a-z0-9-]{1,60}$/', $slug) || !in_array($event, EVENTS, true)) { http_response_code(400); exit; }
if (!is_file(dirname(__DIR__) . "/audit/$slug/index.html")) { http_response_code(404); exit; }

$clean = function ($v, $n = 200) { return mb_substr(preg_replace('/[\x00-\x1F]/u', ' ', (string)$v), 0, $n); };
$data = is_array($in['data'] ?? null) ? $in['data'] : [];
$data = array_slice(array_map(fn($v) => is_scalar($v) ? $clean($v) : '', $data), 0, 10, true);

$ip = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? $_SERVER['REMOTE_ADDR'] ?? '';
$ipMasked = preg_replace('/\.\d+$/', '.0', preg_replace('/:[0-9a-f]*:[0-9a-f]*$/i', ':0:0', $ip));

$row = [
  'ts' => gmdate('c'),
  'slug' => $slug,
  'event' => $event,
  'sid' => $clean($in['sid'] ?? '', 40),
  'vid' => $clean($in['vid'] ?? '', 40),
  'data' => $data,
  'country' => $clean($_SERVER['HTTP_CF_IPCOUNTRY'] ?? '', 5),
  'ip' => $ipMasked,
  'ua' => $clean($_SERVER['HTTP_USER_AGENT'] ?? '', 180),
  'ref' => $clean($data['ref'] ?? '', 200),
];
@file_put_contents($log, json_encode($row, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);

if (in_array($event, ALERT_EVENTS, true)) {
  $what = $event === 'unlock' ? 'opened their audit (entered the password)' : 'clicked "' . $clean($data['label'] ?? 'a link', 60) . '"';
  $brand = $clean($data['brand'] ?? $slug, 60);
  $subject = "[Audit] $brand $what";
  $body = "$brand $what.\n\nPage: https://meetkhunt.com/audit/$slug/\nTime (UTC): {$row['ts']}\nDevice: {$row['ua']}\nSession: {$row['sid']}\n";
  @mail(ALERT_TO, $subject, $body, "From: Meet Khunt site <tracker@meetkhunt.com>\r\nContent-Type: text/plain; charset=utf-8");
  /* Instant phone push via ntfy (topic stored outside the web root). */
  $cfg = @json_decode(@file_get_contents($dir . '/config.json') ?: '{}', true);
  if (!empty($cfg['ntfy'])) {
    $ctx = stream_context_create(['http' => [
      'method' => 'POST',
      'timeout' => 4,
      'header' => "Title: $brand $what\r\nTags: eyes\r\nClick: https://meetkhunt.com/audit/$slug/\r\nContent-Type: text/plain",
      'content' => "Time (UTC): {$row['ts']}\nDevice: {$row['ua']}",
    ]]);
    @file_get_contents('https://ntfy.sh/' . $cfg['ntfy'], false, $ctx);
  }
}

http_response_code(204);

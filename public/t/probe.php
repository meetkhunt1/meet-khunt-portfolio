<?php
header('Content-Type: application/json');
echo json_encode(['php' => PHP_VERSION, 'mail' => function_exists('mail'), 'writable' => is_writable(__DIR__), 'parent_writable' => is_writable(dirname(__DIR__, 2)), 'dir' => basename(dirname(__DIR__))]);

<?php
/**
 * Ethiopian Political Posts API
 * Standalone PHP API (works without Laravel)
 */

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Authorization');

// Handle preflight requests
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Database configuration
$db_config = [
    'host' => '127.0.0.1',
    'port' => 3306,
    'database' => 'ethiopian_posts',
    'username' => 'ethio_user',
    'password' => 'ethio_pass_2024',
    'charset' => 'utf8mb4'
];

// Connect to database
try {
    $dsn = "mysql:host={$db_config['host']};port={$db_config['port']};dbname={$db_config['database']};charset={$db_config['charset']}";
    $pdo = new PDO($dsn, $db_config['username'], $db_config['password']);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
    $pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);
} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'message' => 'Database connection failed',
        'error' => $e->getMessage()
    ]);
    exit();
}

// Get request URI and method
$request_uri = $_SERVER['REQUEST_URI'];
$request_method = $_SERVER['REQUEST_METHOD'];

// Parse the path
$path = parse_url($request_uri, PHP_URL_PATH);
$path = str_replace('/api', '', $path);
$path = trim($path, '/');

// Get query parameters
$type = $_GET['type'] ?? null;

// Route handling
if ($request_method === 'GET') {
    
    // Health check
    if ($path === 'health' || $path === '') {
        echo json_encode([
            'status' => 'ok',
            'message' => 'Ethiopian Posts API is running',
            'timestamp' => date('c')
        ]);
        exit();
    }
    
    // Get all posts or filtered posts
    if ($path === 'posts') {
        try {
            $sql = "SELECT * FROM posts";
            $params = [];
            
            // Apply filter if type is provided
            if ($type && in_array($type, ['information', 'incident'])) {
                $sql .= " WHERE classification = :type";
                $params[':type'] = $type;
            }
            
            $sql .= " ORDER BY post_date DESC";
            
            $stmt = $pdo->prepare($sql);
            $stmt->execute($params);
            $posts = $stmt->fetchAll();
            
            echo json_encode([
                'success' => true,
                'count' => count($posts),
                'filter' => $type ?? 'all',
                'data' => $posts
            ]);
            
        } catch (PDOException $e) {
            http_response_code(500);
            echo json_encode([
                'success' => false,
                'message' => 'Error fetching posts',
                'error' => $e->getMessage()
            ]);
        }
        exit();
    }
    
    // Get single post
    if (preg_match('/^posts\/(\d+)$/', $path, $matches)) {
        $id = $matches[1];
        
        try {
            $stmt = $pdo->prepare("SELECT * FROM posts WHERE id = :id");
            $stmt->execute([':id' => $id]);
            $post = $stmt->fetch();
            
            if ($post) {
                echo json_encode([
                    'success' => true,
                    'data' => $post
                ]);
            } else {
                http_response_code(404);
                echo json_encode([
                    'success' => false,
                    'message' => 'Post not found'
                ]);
            }
            
        } catch (PDOException $e) {
            http_response_code(500);
            echo json_encode([
                'success' => false,
                'message' => 'Error fetching post',
                'error' => $e->getMessage()
            ]);
        }
        exit();
    }
    
    // Get statistics
    if ($path === 'posts/stats' || $path === 'stats') {
        try {
            $total = $pdo->query("SELECT COUNT(*) as count FROM posts")->fetch()['count'];
            $info = $pdo->query("SELECT COUNT(*) as count FROM posts WHERE classification = 'information'")->fetch()['count'];
            $incident = $pdo->query("SELECT COUNT(*) as count FROM posts WHERE classification = 'incident'")->fetch()['count'];
            
            $latest = $pdo->query("SELECT post_date FROM posts ORDER BY post_date DESC LIMIT 1")->fetch();
            $oldest = $pdo->query("SELECT post_date FROM posts ORDER BY post_date ASC LIMIT 1")->fetch();
            
            echo json_encode([
                'success' => true,
                'data' => [
                    'total' => (int)$total,
                    'information' => (int)$info,
                    'incident' => (int)$incident,
                    'latest_post' => $latest['post_date'] ?? null,
                    'oldest_post' => $oldest['post_date'] ?? null
                ]
            ]);
            
        } catch (PDOException $e) {
            http_response_code(500);
            echo json_encode([
                'success' => false,
                'message' => 'Error fetching statistics',
                'error' => $e->getMessage()
            ]);
        }
        exit();
    }
}

// 404 - Route not found
http_response_code(404);
echo json_encode([
    'success' => false,
    'message' => 'Endpoint not found',
    'path' => $path,
    'method' => $request_method
]);

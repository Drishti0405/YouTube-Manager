import json

class YouTubeManager:

    def __init__(self, filename="youtube.txt"):
        self.filename = filename
        self.videos = []

    def load_videos(self):
        try:
            with open(self.filename, "r") as f:
                self.videos = json.load(f)
        except (FileNotFoundError):
            self.videos = []

    def save_videos(self):
        with open(self.filename, "w") as f:
            json.dump(self.videos, f, indent=4)

    def list_videos(self):
        if not self.videos:
            print("\n No videos found!\n")
            return
        print("\nYouTube Videos:")
        idx = 1
        for video in self.videos:
            print(f"{idx}. {video['title']} ({video['duration']})")
            idx += 1
        print()

    def add_video(self):
        title = input("Enter video title: ").strip()
        duration = input("Enter video duration (e.g., 10:30): ").strip()
        if title and duration:
            self.videos.append({"title": title, "duration": duration})
            self.save_videos()
            print("Video added successfully!\n")
        else:
            print("Title and duration cannot be empty!\n")

    def delete_video(self):
        self.list_videos()
        if not self.videos:
            return
        try:
            idx = int(input("Enter video number to delete: ")) - 1
            if 0 <= idx < len(self.videos):
                deleted = self.videos.pop(idx)
                self.save_videos()
                print(f"Deleted video: {deleted['title']}\n")
            else:
                print("Invalid video number!\n")
        except ValueError:
            print("Please enter a valid number!\n")

    def update_video(self):
        self.list_videos()
        if not self.videos:
            return
        try:
            idx = int(input("Enter video number to update: ")) - 1
            if 0 <= idx < len(self.videos):
                video = self.videos[idx]
                print(f"Editing: {video['title']} ({video['duration']})")
                new_title = input("Enter new title (leave blank to keep same): ").strip()
                new_duration = input("Enter new duration (leave blank to keep same): ").strip()

                if new_title:
                    video["title"] = new_title
                if new_duration:
                    video["duration"] = new_duration

                self.save_videos()
                print("Video updated successfully!\n")
            else:
                print("Invalid video number!\n")
        except ValueError:
            print("Please enter a valid number!\n")


    def run(self):
        while True:
            print("\n YouTube Manager | Choose an option")
            print("1. List all videos")
            print("2. Add a new video")
            print("3. Delete a video")
            print("4. Update a video")
            print("5. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                self.list_videos()
            elif choice == "2":
                self.add_video()
            elif choice == "3":
                self.delete_video()
            elif choice == "4":
                self.update_video()
            elif choice == "5":
                print("Exiting YouTube Manager...See you soon!")
                break
            else:
                print("Invalid input! Please try again.\n")


if __name__ == "__main__":
    manager = YouTubeManager()
    manager.run()    